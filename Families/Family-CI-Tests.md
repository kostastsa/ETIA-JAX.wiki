<!-- meta
title: Conditional independence tests
-->

## Summary

Statistical tests of the hypothesis that X and Y are independent given a set Z. Constraint-based and hybrid searches use them as their only access to the data.

## Shared structure

This section is not written yet.

## Members

The table comes from the status tables of the entries (`python3 _tools/wiki.py build`).

<!-- members -->
### Discrete

| Entry | Kind | Summary | In ETIA-JAX | Text | Review |
|---|---|---|---|---|---|
| [Chi-square test](Chi-Square-Test) | CI test | A test of conditional independence of discrete variables with the Pearson chi-square statistic in each stratum of Z. | done (inc. 2) | stub | ❌ |
| [[CMIsymb]] | CI test | A test of zero conditional mutual information of symbolic (discrete) variables, with a permutation null (tigramite). | done (inc. 2) | stub | ❌ |
| [G-square test](G-Square-Test) | CI test | A likelihood-ratio test of conditional independence of discrete variables (Tetrad). | done (inc. 2) | stub | ❌ |
| [[Gsquared]] | CI test | The G-square test of tigramite. | done (inc. 2) | stub | ❌ |

### Gaussian

| Entry | Kind | Summary | In ETIA-JAX | Text | Review |
|---|---|---|---|---|---|
| [Fisher z test](FisherZ) | CI test | A test of zero partial correlation with the Fisher z transform, for linear-Gaussian data. | done (inc. 2) | draft | ❌ |
| [[ParCorr]] | CI test | A test of zero partial correlation with a Student t distribution (tigramite). | done (inc. 2) | stub | ❌ |
| [[ParCorrWLS]] | CI test | ParCorr with weighted least squares residuals, for heteroskedastic data (tigramite). | done (inc. 2) | stub | ❌ |
| [[RobustParCorr]] | CI test | ParCorr after a transform of each variable to normal scores (tigramite). | done (inc. 2) | stub | ❌ |

### Mixed

| Entry | Kind | Summary | In ETIA-JAX | Text | Review |
|---|---|---|---|---|---|
| [Conditional Gaussian LRT](CG-LRT) | CI test | A likelihood-ratio test for mixed data under the conditional Gaussian model (Tetrad). | done (inc. 2) | stub | ❌ |
| [Degenerate Gaussian LRT](DG-LRT) | CI test | A likelihood-ratio test for mixed data that embeds the discrete variables as indicators in a Gaussian model (Tetrad). | done (inc. 2) | stub | ❌ |
| [[RegressionCI]] | CI test | A test that compares regression models with and without X for mixed data (tigramite). | done (inc. 2) | stub | ❌ |

### Nonparametric

| Entry | Kind | Summary | In ETIA-JAX | Text | Review |
|---|---|---|---|---|---|
| [[CCI]] | CI test | The conditional correlation independence test of Tetrad, for nonlinear and non-Gaussian data. | done (inc. 2) | stub | ❌ |
| [[CMIknn]] | CI test | A test of zero conditional mutual information with a k-nearest-neighbor estimator and a local permutation null (tigramite). | done (inc. 2) | stub | ❌ |
| [[GPDC]] | CI test | Gaussian process regression on Z, then a distance correlation test of the residuals (tigramite). | done (inc. 2) | stub | ❌ |
| [[KCI]] | CI test | The kernel conditional independence test. | no | stub | ❌ |
<!-- /members -->

## Relations to other families

This section is not written yet.

## References
