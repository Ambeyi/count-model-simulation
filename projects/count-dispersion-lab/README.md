# Count Dispersion Lab

Compare theoretical Poisson and negative-binomial count distributions at a shared mean. This standalone Python project explores how dispersion affects zero counts, variance and upper-tail probability.

## Features

- Configurable mean, negative-binomial size and displayed count range.
- Probability tables for each integer count, without renormalising the displayed range.
- Summary exports containing variance, variance-to-mean ratio, zero probability and remaining tail mass.
- Standard-library runtime and reproducible synthetic parameter scenarios.

## Run

Requires Python 3.10 or later. From this project directory:

```bash
python run.py examples/scenarios.json --output results
python -m unittest -v
```

The command writes `probabilities.csv` and `summary.csv` to the output directory, replacing matching files. No package installation is required.

## Example results

These are mathematical distributions using synthetic parameter settings, not observations or fitted models. All four scenarios have mean 4 and display counts 0 through 40.

| Distribution | Size | Variance | Variance / mean | Probability of zero |
| --- | ---: | ---: | ---: | ---: |
| Poisson | — | 4 | 1 | 0.018316 |
| Negative binomial | 8 | 6 | 1.5 | 0.039018 |
| Negative binomial | 2 | 12 | 3 | 0.111111 |
| Negative binomial | 0.5 | 36 | 9 | 0.333333 |

At a fixed mean, smaller negative-binomial size produces more dispersion and a larger zero probability. For size 0.5, approximately 0.1946% of probability lies above count 40.

## Project files

- `distributions.py`: probability and summary calculations.
- `run.py`: JSON-to-CSV command-line workflow.
- `examples/scenarios.json`: four reproducible configurations.
- `results/`: 164 probability rows and four scenario summaries.
- `test_distributions.py`: eight mathematical and input-validation tests.
- [Methods](METHODS.md): parameterisation and numerical limits.
- [Data dictionary](DATA_DICTIONARY.md): configuration and output fields.

The example probabilities and tail masses were independently compared with SciPy to absolute tolerance 1e-12. SciPy is optional and is not needed to run the project.
