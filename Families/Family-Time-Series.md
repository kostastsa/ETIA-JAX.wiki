<!-- meta
title: Time series
-->

## Summary

Searches for causal graphs of multivariate time series, with lagged and contemporaneous edges.

## Shared structure

The members find a **time-series graph**: one node $X^i_t$ for each variable and time step, with lagged edges $X^i_{t-\tau} \to X^j_t$ ($\tau \geq 1$) and possibly contemporaneous edges ($\tau = 0$). Three assumptions are common to all members:

1. **Stationarity.** The causal structure repeats in time: if $X^i_{t-\tau} \to X^j_t$, then the same link exists at each t (Malinsky and Spirtes 2018, p. 26). Thus the search uses a window of $\tau_{\max} + 1$ time steps.
2. **Time order.** An effect cannot come before its cause. Lagged edges are thus oriented forward in time ([[Background-Knowledge]] with one tier per time step).
3. **Autocorrelation.** Each series depends on its own past. This makes the CI tests difficult: large conditioning sets reduce the power, and small ones leave spurious links. The members differ in how they choose the conditioning sets.

**Two lines of methods.**

| Line | Members | Latent confounders | Main idea |
|---|---|---|---|
| Tetrad (FCI/GFCI with tiers) | [[SVAR-FCI]], [[SVAR-GFCI]] | yes | tier knowledge and copies of each change to the homologous pairs |
| Tigramite (PCMCI family) | [[PCMCI]], [[PCMCI-Plus]] | no | small conditioning sets with the parents of both nodes (MCI) |
| Tigramite (PCMCI family) | [[LPCMCI]] | yes | default conditions and early parent identification |

[[Granger-Causality]] is the classical prediction-based concept. It is a CI statement with full conditioning on the past.

## Members

The table comes from the meta data of the entries (`python3 _tools/wiki.py build`).

<!-- members -->
### Tetrad

| Entry | Kind | Summary | In ETIA-JAX | Text | Review |
|---|---|---|---|---|---|
| [[SVAR-FCI]] | algorithm | FCI on a lagged table with tier knowledge, with each removal and mark copied to the other lags. | done (inc. 6) | draft | ❌ |
| [[SVAR-GFCI]] | algorithm | GFCI on a lagged table with tier knowledge, with each change copied to the other lags. | done (inc. 6) | draft | ❌ |

### Tigramite

| Entry | Kind | Summary | In ETIA-JAX | Text | Review |
|---|---|---|---|---|---|
| [[LPCMCI]] | algorithm | Latent PCMCI: a time-series search that permits latent confounders. | done (inc. 6) | draft | ❌ |
| [[PCMCI]] | algorithm | A PC-like selection of the lagged parents, then the momentary conditional independence (MCI) tests. | done (inc. 6) | draft | ❌ |
| [PCMCI+](PCMCI-Plus) | algorithm | PCMCI with contemporaneous edges and their orientation. | done (inc. 6) | draft | ❌ |

| Entry | Kind | Summary | In ETIA-JAX | Text | Review |
|---|---|---|---|---|---|
| [Granger causality](Granger-Causality) | concept | X Granger-causes Y when the past of X improves the prediction of Y given the past of Y. |  | draft | ❌ |
<!-- /members -->

## Relations to other families

- [[Family-Constraint-Based]] and [[Family-Hybrid]]: SVAR-FCI and SVAR-GFCI are FCI and GFCI on a lagged table. The PCMCI family adapts the PC skeleton search.
- [[Family-CI-Tests]]: the tigramite tests ([[ParCorr]], [[GPDC]], [[CMIknn]], [[CMIsymb]], [[RegressionCI]]) come from this line of work.
- [[Foundations]]: the outputs are time-series versions of the [[CPDAG]] and the [[PAG]].

## References

- Malinsky, D. and Spirtes, P. (2018). Causal structure learning from multivariate time series in settings with unmeasured confounding. In *Proceedings of the 2018 ACM SIGKDD Workshop on Causal Discovery*, PMLR 92: 23–47. [PMLR](https://proceedings.mlr.press/v92/malinsky18a.html)
- Runge, J., Nowack, P., Kretschmer, M., Flaxman, S. and Sejdinovic, D. (2019). Detecting and quantifying causal associations in large nonlinear time series datasets. *Science Advances* 5(11): eaau4996. [doi:10.1126/sciadv.aau4996](https://doi.org/10.1126/sciadv.aau4996)
- Runge, J., Gerhardus, A., Varando, G., Eyring, V. and Camps-Valls, G. (2023). Causal inference for time series. *Nature Reviews Earth & Environment* 4: 487–505. [doi:10.1038/s43017-023-00431-y](https://doi.org/10.1038/s43017-023-00431-y)
