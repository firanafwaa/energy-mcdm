# Methods and data dictionary

## Annual CSV

Use one row per firm in each year from 2023 through 2025. Use decimal points and unrounded ratios where possible. Only c2 can be blank. Keep the following column order.

| Field | Definition | Direction |
|---|---|---|
| firm | Unique firm code using letters, digits or underscores | ID |
| year | Calendar year | ID |
| c1 | Energy consumption in GJ / revenue in million IDR | Lower |
| c2 | Renewable GJ / reconciled total GJ, fraction from 0 to 1 | Higher |
| c3 | Emissions in tonnes CO₂e / revenue in million IDR | Lower |
| c4 | Environmental disclosure index from 0 to 1 | Higher |
| c1_reconciled | Reconciled total GJ / revenue in million IDR | Lower |
| flag | 1 for a source or coverage qualification to screen out of R12, otherwise 0 | Filter |

The study uses 31 environmental disclosure items. Divide the number disclosed by 31. Missing reports require review before scoring. A zero renewable share requires evidence of zero use. Leave an unknown share blank. Keep scopes, boundaries, currency conversions and reporting periods consistent across each ratio.

Compute the arithmetic mean of each firm's annual ratios. A missing share in any year removes that firm from J17, R17 and R12. Any annual flag excludes it from R12. P and J retain these firms. Recalculate all reference points after each filter.

## Specifications

- P uses c1 and c3 with equal weights.
- J uses c1, c3 and c4 with equal weights.
- R17 and R12 use c1_reconciled, c2, c3 and c4. The study weights rounded to four decimals are 0.2523, 0.2469, 0.2443 and 0.2565. The code uses full precision.
- J17 removes c2 from R17 and rescales the other weights to sum to one. It retains reconciled intensity.

## Reading the outputs

**VIKOR.** For each criterion, divide the distance from its best value by its range and multiply by its weight. S sums these losses and R takes their maximum. With min–max scaling across firms, Q = v × scale(S) + (1 − v) × scale(R). Lower Q ranks first. Increasing v gives more weight to total loss. Default v is 0.5.

With n firms, DQ = 1/(n − 1). If the gap between the two lowest Q values is below DQ, include every firm strictly within DQ of the leader. Otherwise select the leader if it minimizes S or R. If it does neither, include the runner-up as well. The compromise column records membership.

**TOPSIS.** Divide each raw column by its Euclidean norm and multiply by its weight. Measure Euclidean distances to the best and worst vectors, respecting each direction. CC = distance to worst / sum of both distances. Higher CC ranks first.

**EDAS.** Divide each raw deviation from its column mean by that mean. Reverse the sign for costs. SP sums weighted positive deviations. SN sums weighted magnitudes of negative deviations. AS = (SP/max(SP) + 1 − SN/max(SN))/2. Higher AS ranks first.

Constant criteria contribute zero loss and distance. A zero denominator in a normalized component gives zero for that component. Coincident TOPSIS ideals yield CC = 0.5. Exact score ties share the lowest occupied rank. A model needs at least two firms.

## Interpretation

The methods reward different profiles. A large single shortfall affects VIKOR through R, while TOPSIS measures distance and EDAS compares each indicator with the sample mean. Revenue movements can change intensity without a change in physical emissions. More disclosure alone does not establish a reduction in emissions. Changes between R17 and R12 also reflect new comparison points.
