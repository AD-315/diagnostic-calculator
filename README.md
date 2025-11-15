# Diagnostic Test Probability Calculator

A Python-based medical diagnostic calculator that uses **Bayes' Theorem** to compute the probability of disease given diagnostic test results. This tool helps medical professionals interpret test outcomes by calculating post-test probabilities based on disease prevalence, test sensitivity, and test specificity.

##  Overview

This application provides immediate calculations of disease probability based on:

- **Prevalence**: Prior probability of disease in the population (P(Disease))
- **Sensitivity**: Probability of testing positive given the disease is present (P(Test+|Disease+))
- **Specificity**: Probability of testing negative given the disease is absent (P(Test-|Disease-))

The calculator computes:
- **P(Disease|Test+)**: Probability of having the disease given a positive test
- **P(Disease|Test-)**: Probability of having the disease given a negative test

## Mathematical Foundation

### Bayes' Theorem

The calculator implements Bayes' Theorem to update probability estimates:

```
P(Disease|Test+) = [P(Test+|Disease) × P(Disease)] / P(Test+)

Where:
P(Test+) = P(Test+|Disease) × P(Disease) + P(Test+|No Disease) × P(No Disease)
```

Similarly for negative tests:

```
P(Disease|Test-) = [P(Test-|Disease) × P(Disease)] / P(Test-)

Where:
P(Test-) = P(Test-|Disease) × P(Disease) + P(Test-|No Disease) × P(No Disease)
```

### Key Concepts

- **Prior Probability**: The prevalence of disease before testing
- **Likelihood**: The probability of the test result given disease status
- **Posterior Probability**: The updated probability after considering test results
- **Marginal Probability**: The overall probability of a test result


### Prerequisites

- Python 3.7 or higher
- No external dependencies required (uses only Python standard library)

### Setup

1. Clone the repository:
```bash
git clone https://github.com/AD-315/diagnostic-calculator.git
cd diagnostic-calculator
```

2. Verify Python installation:
```bash

python3 --version
```

3. Run the application:
```bash

python3 diagnostic_calculator.py
```

##  Usage

```bash
python diagnostic_calculator.py
```

You'll be prompted to enter:
1. Disease prevalence (0-100%)
2. Test sensitivity (0-100%)
3. Test specificity (0-100%)

Example session:
```
==================================================================
DIAGNOSTIC TEST PROBABILITY CALCULATOR
Using Bayes' Theorem for Medical Diagnostics
==================================================================

Please enter the following parameters (as percentages):

Prevalence of disease (0-100%): 10
Sensitivity - P(Test+|Disease+) (0-100%): 95
Specificity - P(Test-|Disease-) (0-100%): 90

==================================================================
DIAGNOSTIC TEST PROBABILITY CALCULATOR - RESULTS
==================================================================

INPUT PARAMETERS:
  Prevalence (Prior):  10.00%
  Sensitivity:         95.00%
  Specificity:         90.00%

----------------------------------------------------------------------
BAYES' THEOREM CALCULATIONS:
----------------------------------------------------------------------

P(Disease|Test+) = [P(Test+|Disease) × P(Disease)] / P(Test+)
                 = [0.9500 × 0.1000] / 0.1850
                 = 0.5135
                 = 51.35%

P(Disease|Test-) = [P(Test-|Disease) × P(Disease)] / P(Test-)
                 = [0.0500 × 0.1000] / 0.8150
                 = 0.0061
                 = 0.61%

==================================================================
CLINICAL INTERPRETATION:
==================================================================

✓ POSITIVE TEST RESULT:
  Probability of Disease: 51.35%
  Interpretation: Moderate-high probability - disease is likely

✓ NEGATIVE TEST RESULT:
  Probability of Disease: 0.61%
  Interpretation: Very low probability - negative test is reassuring

==================================================================
```