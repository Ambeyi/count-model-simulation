# Data dictionary

## JSON configuration

Supply a nonempty array of scenario objects. Scenario names must be unique nonblank strings.

| Field | Meaning |
| --- | --- |
| name | Scenario label |
| model | `poisson` or `negative_binomial` |
| mean | Nonnegative finite expected count, at most 1000 |
| size | Required for negative binomial; finite 0.001–10000; ignored for Poisson |
| maximum | Inclusive largest displayed count; integer 0–10000; defaults to 40 |

## probabilities.csv

| Column | Meaning |
| --- | --- |
| scenario | Configuration name |
| count | Integer count from zero through maximum |
| probability | Theoretical P(X=count) |

## summary.csv

| Column | Meaning |
| --- | --- |
| scenario | Configuration name |
| model | Distribution family |
| mean | Expected count |
| size | Negative-binomial size; blank for Poisson |
| variance | Full-distribution variance |
| variance_to_mean | Variance divided by mean; blank at zero mean |
| zero_probability | P(X=0) |
| maximum | Largest displayed count |
| displayed_mass | Sum of displayed point probabilities |
| tail_probability | Complement of displayed mass, clipped at zero for rounding |

Probabilities use a 0–1 scale. Summary moments describe the full distribution, not a truncated distribution. See METHODS.md for floating-point limits.
