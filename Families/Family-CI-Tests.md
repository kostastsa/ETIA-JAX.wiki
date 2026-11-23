<!-- meta
title: Conditional independence tests
-->

## Summary

Statistical tests of the hypothesis that X and Y are independent given a set Z. Constraint-based and hybrid searches use them as their only access to the data.

## Shared structure

Each test answers one query $X \perp Y \mid Z$ with a statistic and a p-value. A search accepts independence when the p-value is larger than alpha. All tests of the family share four parts:

1. **A measure of dependence** given Z: a partial correlation, a likelihood ratio, a conditional mutual information, or a kernel or distance statistic.
2. **A way to remove Z**: regression of X and Y on Z (linear, Gaussian process, kernel), or stratification by the values of Z (discrete data).
3. **A null distribution**: an asymptotic law (normal, Student t, chi-square), a permutation that keeps the dependence on Z, or a simulated distribution.
4. **A decision rule**: p-value against alpha. Some tests in ETIA compare the statistic with a fixed threshold instead.

The groups of the family differ in the data types and the form of dependence that they can find:

| Group | Data | Dependence | Null distribution |
|---|---|---|---|
| Gaussian | continuous | linear | normal or Student t |
| Discrete | categorical | any (on the table) | chi-square or permutation |
| Mixed | continuous and categorical | linear or (multinomial) logistic | chi-square |
| Nonparametric | continuous | nonlinear | permutation, simulation or Gamma approximation |

**Cost.** A search asks thousands of queries, often with the same conditioning set size. ETIA-JAX makes many queries of the Gaussian and discrete tests in one `jax.vmap` call. The nonparametric tests work on dense n × n matrices, which fit the GPU.

**Errors of a search.** A false independence removes a true edge. A false dependence keeps an extra edge. With a finite sample, the size and the power of the test decide the accuracy of the search more than the search rules do.

## Members

The table comes from the meta data of the entries (`python3 _tools/wiki.py build`).

<!-- members -->
### Discrete

| Entry | Kind | Summary | In ETIA-JAX | Text | Review |
|---|---|---|---|---|---|
| [Chi-square test](Chi-Square-Test) | CI test | A test of conditional independence of discrete variables with the Pearson chi-square statistic in each stratum of Z. | done (inc. 2) | draft | ❌ |
| [[CMIsymb]] | CI test | A test of zero conditional mutual information of symbolic (discrete) variables, with a permutation null (tigramite). | done (inc. 2) | draft | ❌ |
| [G-square test](G-Square-Test) | CI test | A likelihood-ratio test of conditional independence of discrete variables (Tetrad). | done (inc. 2) | draft | ❌ |
| [[Gsquared]] | CI test | The G-square test of tigramite. | done (inc. 2) | draft | ❌ |

### Gaussian

| Entry | Kind | Summary | In ETIA-JAX | Text | Review |
|---|---|---|---|---|---|
| [Fisher z test](FisherZ) | CI test | A test of zero partial correlation with the Fisher z transform, for linear-Gaussian data. | done (inc. 2) | draft | ❌ |
| [[ParCorr]] | CI test | A test of zero partial correlation with a Student t distribution (tigramite). | done (inc. 2) | draft | ❌ |
| [[ParCorrWLS]] | CI test | ParCorr with weighted least squares residuals, for heteroskedastic data (tigramite). | done (inc. 2) | draft | ❌ |
| [[RobustParCorr]] | CI test | ParCorr after a transform of each variable to normal scores (tigramite). | done (inc. 2) | draft | ❌ |

### Mixed

| Entry | Kind | Summary | In ETIA-JAX | Text | Review |
|---|---|---|---|---|---|
| [Conditional Gaussian LRT](CG-LRT) | CI test | A likelihood-ratio test for mixed data under the conditional Gaussian model (Tetrad). | done (inc. 2) | draft | ❌ |
| [Degenerate Gaussian LRT](DG-LRT) | CI test | A likelihood-ratio test for mixed data that embeds the discrete variables as indicators in a Gaussian model (Tetrad). | done (inc. 2) | draft | ❌ |
| [[RegressionCI]] | CI test | A test that compares regression models with and without X for mixed data (tigramite). | done (inc. 2) | draft | ❌ |

### Nonparametric

| Entry | Kind | Summary | In ETIA-JAX | Text | Review |
|---|---|---|---|---|---|
| [[CCI]] | CI test | The conditional correlation independence test of Tetrad, for nonlinear and non-Gaussian data. | done (inc. 2) | draft | ❌ |
| [[CMIknn]] | CI test | A test of zero conditional mutual information with a k-nearest-neighbor estimator and a local permutation null (tigramite). | done (inc. 2) | draft | ❌ |
| [[GPDC]] | CI test | Gaussian process regression on Z, then a distance correlation test of the residuals (tigramite). | done (inc. 2) | draft | ❌ |
| [[KCI]] | CI test | The kernel conditional independence test. | no | draft | ❌ |
<!-- /members -->

## Relations to other families

- [[Family-Constraint-Based]]: [[PC]], [[CPC]] and the FCI family use a CI test for each skeleton and collider decision.
- [[Family-Hybrid]] and [[Family-Time-Series]]: [[GFCI]] and the PCMCI family also use these tests. Tigramite tests come from the time-series literature.
- [[Family-Score-Based]]: several tests have a score with the same likelihood: [[CG-LRT]] and [[CG-BIC]], [[DG-LRT]] and [[DG-BIC]], [[FisherZ]] and [[SEM-BIC]].
- [[Family-Feature-Selection]]: [[FBED]] and [[SES]] use CI tests to find a [[Markov-Blanket]].
- [[Foundations]]: under the [[Causal-Markov-Condition]] and [[Faithfulness]], a correct test gives exactly the [[d-separation]] relations of the causal graph.

## References

- Spirtes, P., Glymour, C. and Scheines, R. (2000). *Causation, Prediction, and Search*, 2nd edition. MIT Press.
- Runge, J. and contributors. *Tigramite: causal inference and causal discovery for time series* (Python package), version 5.2. [GitHub](https://github.com/jakobrunge/tigramite)
- Runge, J., Nowack, P., Kretschmer, M., Flaxman, S. and Sejdinovic, D. (2019). Detecting and quantifying causal associations in large nonlinear time series datasets. *Science Advances* 5(11): eaau4996. [doi:10.1126/sciadv.aau4996](https://doi.org/10.1126/sciadv.aau4996)
