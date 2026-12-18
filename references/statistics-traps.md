# Statistics traps in claims

## Denominators

"500 people harmed" means nothing without "out of how many" and "compared with what". Always ask
for the rate, the comparison group and the time period.

## Absolute vs relative risk

A risk that goes from 2 in 1,000 to 3 in 1,000 is a **50% relative increase** but only a
**0.1 percentage-point absolute increase** (1 extra case per 1,000 people). Headlines usually quote
the relative figure. Number needed to treat (or harm) = 1 / absolute risk difference
= 1 / 0.001 = 1,000.

## Base rates (worked example, natural frequencies)

A condition affects 1% of people. A test detects 90% of true cases (sensitivity) and wrongly flags
9% of healthy people (false-positive rate). Out of 1,000 people:

- 10 have the condition → 9 test positive.
- 990 do not → about 89 test positive anyway.
- Positives = 98, of whom 9 are true. **P(condition | positive) ≈ 9%.**

`scripts/bayes_check.py --prevalence 0.01 --sensitivity 0.9 --fpr 0.09` prints this calculation.
The lesson: when the condition is rare, most positives are false, even with a "90% accurate" test.

## Other traps

- **Percentage vs percentage points**: 10% → 12% is +2 points or +20%.
- **Cherry-picked time windows**: check the full series.
- **Survivorship bias**: only the winners are visible (successful startups, surviving buildings).
- **Correlation ≠ causation**: look for confounders, reverse causation and chance.
- **Regression to the mean**: extreme results tend to be followed by more ordinary ones.
- **Averages hiding spread**: a mean salary can be pulled up by a few very high earners; ask for
  the median.
- **Truncated or dual axes** in charts exaggerate differences.
- **Small samples**: big swings are expected by chance.
- **Multiple comparisons**: test enough things and something will be "significant".
