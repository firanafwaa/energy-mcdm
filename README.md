# Energy & carbon benchmarking in Python

How does a firm's position change when environmental disclosure and renewable energy enter the comparison? This research companion applies **VIKOR, TOPSIS and EDAS** to the same annual panel, making each method's scores and ranks available side by side.

[Method and data dictionary](docs/methods.md) · [Panduan Bahasa Indonesia](docs/panduan.md) · [Research article](https://doi.org/10.31315/eksergi.v23i3.17353)

**All example observations are synthetic.** The 75 rows represent 25 fictional firms over 2023–2025. No source reports, company records or original workbook are distributed. The examples demonstrate the procedure. Reproducing the empirical rankings requires the original annual indicators.

## Run in a terminal

From the project folder, use Python 3.10 or newer. Only the standard library is required. On Windows, replace `python3` with `py`.

```sh
python3 mcdm.py
python3 -m unittest discover -s tests -v
python3 mcdm.py --models R17 R12 --v 0.2 --out results_v02
```

Open `results/R17.csv` in a spreadsheet. At the default setting, DEMO_15 ranks **2nd, 3rd and 3rd** respectively. Its Q is 0.2510, CC is 0.6495 and AS is 0.7828. Each file is sorted by increasing Q. Use the individual rank columns to read the other two orderings.

| Model | Question | Demo firms |
|---|---|---:|
| P | How do energy and carbon intensities compare? | 25 |
| J | What changes when disclosure is included? | 25 |
| J17 | What is the three-criterion baseline within the complete subset? | 17 |
| R17 | What changes when renewable share enters that subset? | 17 |
| R12 | How sensitive are results to five flagged firms? | 12 |

## Using another panel

Copy [the sample](data/synthetic.csv) to a private folder outside the repository and replace its values. Keep the header. Use a fresh output folder for each run.

```sh
python3 mcdm.py ../private/panel.csv --out ../private/scores
```

The program starts with annual ratios. Fuel conversion, report interpretation, disclosure coding and the article's additional robustness checks remain outside this implementation. All results are relative to the selected sample. The model names retain the study's sample sizes even when a new input changes the counts.

## Research and citation

Fira Nafwa Shafitri & Alfian Misran (2026). *Evaluating Energy and Carbon Performance of Listed Indonesian Energy Firms: A Revenue-Based Comparison Using VIKOR, TOPSIS, and EDAS*. Eksergi, 23(3), 141–156. [DOI 10.31315/eksergi.v23i3.17353](https://doi.org/10.31315/eksergi.v23i3.17353).

When referencing a run, include the code revision, data source, model and VIKOR parameter. For bug reports, include the command and a small fictional example. Keep private data out of issues and pull requests.
