"""Energy and carbon benchmarking from annual indicators. Python 3.10+."""
import argparse
import csv
import math
import re
from pathlib import Path
from statistics import mean

WEIGHTS = (0.25229357798165136, 0.24694189602446484,
           0.24426605504587154, 0.2564984709480122)
MODELS = {
    "P": ((0, 2), (.5, .5)),
    "J": ((0, 2, 3), (1/3,)*3),
    "J17": ((4, 2, 3), tuple(WEIGHTS[i]/(1-WEIGHTS[1]) for i in (0, 2, 3))),
    "R17": ((4, 1, 2, 3), WEIGHTS),
    "R12": ((4, 1, 2, 3), WEIGHTS),
}
FIELDS = "firm,year,c1,c2,c3,c4,c1_reconciled,flag".split(",")


def read_panel(path):
    panel = {}
    with open(path, encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream)
        if rows.fieldnames != FIELDS:
            raise ValueError(f"Expected columns {FIELDS}")
        for line, row in enumerate(rows, 2):
            firm, year = row["firm"], int(row["year"])
            annual = panel.setdefault(firm, {})
            if (not re.fullmatch(r"[A-Za-z0-9_]+", firm) or year in annual
                    or row["flag"] not in ("0", "1") or None in row):
                raise ValueError(f"Invalid row or duplicate at line {line}")
            vals = [None if k == "c2" and row[k] == "" else float(row[k])
                    for k in FIELDS[2:7]]
            if any(x is not None and (not math.isfinite(x) or x < 0 or
                   (i in (1, 3) and x > 1)) for i, x in enumerate(vals)):
                raise ValueError(f"Invalid indicator at line {line}")
            annual[year] = (*vals, int(row["flag"]))
    out = {}
    for firm, annual in sorted(panel.items()):
        if set(annual) != {2023, 2024, 2025}:
            raise ValueError(f"Expected 2023–2025 for {firm}")
        cols = list(zip(*annual.values()))
        out[firm] = [mean(c) if None not in c else None for c in cols[:5]]
        out[firm].append(max(cols[5]))
    return out


def scale(x, values):
    span = max(values) - min(values)
    return (x - min(values))/span if span else 0.0


def calculate(panel, model, v=0.5):
    """Return per-firm diagnostics, ranks and compromise membership."""
    if not 0 <= v <= 1:
        raise ValueError("v must be in [0,1]")
    indices, weights = MODELS[model]
    sample = {f: row for f, row in panel.items()
              if model in ("P", "J") or
              (row[1] is not None and (model != "R12" or not row[5]))}
    if len(sample) < 2:
        raise ValueError(f"{model} needs at least two eligible firms")
    parts = {f: [] for f in sample}
    for i, weight in zip(indices, weights):
        col = [r[i] for r in sample.values()]
        low, high = min(col), max(col)
        best, worst = (low, high) if i in (0, 2, 4) else (high, low)
        norm, avg = math.hypot(*col), mean(col)
        for firm, row in sample.items():
            x = row[i]
            loss = weight*abs(best-x)/(high-low) if high > low else 0
            factor = weight/norm if norm else 0
            delta = weight*(x-avg)/avg if avg else 0
            if best == low:
                delta *= -1
            parts[firm].append((loss, factor*(x-best), factor*(x-worst),
                                max(delta, 0), max(-delta, 0)))
    results = {}
    for firm, components in parts.items():
        loss, pos, neg, sp, sn = zip(*components)
        dp, dn = math.hypot(*pos), math.hypot(*neg)
        results[firm] = dict(S=sum(loss), R=max(loss),
                             CC=dn/(dp+dn) if dp+dn else .5, SP=sum(sp), SN=sum(sn))
    cols = {k: [r[k] for r in results.values()] for k in ("S", "R", "SP", "SN")}
    for r in results.values():
        r["Q"] = v*scale(r["S"], cols["S"]) + (1-v)*scale(r["R"], cols["R"])
        r["AS"] = (r["SP"]/(max(cols["SP"]) or 1) + 1 -
                   r["SN"]/(max(cols["SN"]) or 1))/2
    for key, method in zip(("Q", "CC", "AS"), ("VIKOR", "TOPSIS", "EDAS")):
        order = sorted((r[key] for r in results.values()), reverse=key != "Q")
        for r in results.values():
            r[method] = order.index(r[key])+1
    ordered = sorted(results.values(), key=lambda r: r["Q"])
    first = ordered[0]
    dq = 1/(len(ordered)-1)
    stable = any(first[k] == min(cols[k]) for k in ("S", "R"))
    advantage = ordered[1]["Q"] - first["Q"] >= dq
    for r in ordered:
        r["compromise"] = (r["Q"]-first["Q"] < dq or
                           (advantage and not stable and r["VIKOR"] <= 2))
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", default="data/synthetic.csv")
    parser.add_argument("--out", type=Path, default=Path("results"))
    parser.add_argument("--v", type=float, default=.5)
    parser.add_argument("--models", nargs="+", choices=list(MODELS), default=list(MODELS))
    args = parser.parse_args()
    panel = read_panel(args.input)
    outputs = {m: calculate(panel, m, args.v) for m in args.models}
    args.out.mkdir(exist_ok=True, parents=True)
    for model, scores in outputs.items():
        path = args.out / (model + ".csv")
        with path.open("w", newline="", encoding="utf-8") as stream:
            writer = csv.DictWriter(stream, ["firm", "v", *next(iter(scores.values()))])
            writer.writeheader()
            for firm in sorted(scores, key=lambda f: scores[f]["Q"]):
                writer.writerow(dict(firm=firm, v=args.v, **scores[firm]))
        print(path, len(scores), "firms")


if __name__ == "__main__":
    main()
