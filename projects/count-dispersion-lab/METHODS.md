# Methods

For Poisson counts with mean μ, P(X=k) = exp(-μ) μ^k / k! and variance equals μ.

For negative-binomial counts, size r may be any positive real number. The success probability is p = r / (r + μ). The probability mass is Γ(k+r) / [Γ(r) Γ(k+1)] × p^r × (1-p)^k. Its variance is μ + μ²/r. Size controls dispersion; increasing size at a fixed mean approaches the Poisson distribution.

Calculations use log probabilities and Python's `lgamma` to avoid explicit factorials. The zero-mean distribution places all mass at zero. Its variance-to-mean ratio is undefined and exported as an empty cell.

The displayed range includes zero through `maximum`. Displayed mass is the floating-point sum of that range; tail probability is max(0, 1 - displayed mass). The probabilities are never rescaled to sum to one within the displayed window. Tiny tails can be dominated by subtraction error, so values near machine precision should not be interpreted as precise rare-event estimates. Very small point probabilities may underflow to zero.

Accepted parameter bounds are mean 0–1000, integer maximum 0–10000 and negative-binomial size 0.001–10000, all inclusive. Mean and size must be finite. These are computational input limits, not scientific validity criteria.

This project calculates theoretical probability profiles. It does not estimate parameters, generate random samples, test model fit or establish which distribution suits an observed dataset.

## Verification

Eight unit tests cover known Poisson probabilities, a geometric special case, dispersion, total mass, zero means, a zero-width window and invalid inputs. Independent SciPy comparisons cover all 164 example probabilities and four tail masses with absolute tolerance 1e-12. Absolute agreement does not establish relative accuracy for extremely small tails.
