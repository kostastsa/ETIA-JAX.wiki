<!-- meta
title: Functional causal models
-->

## Summary

Methods that use the form of the structural equations (non-Gaussian noise, additive noise) to orient edges in one Markov equivalence class. ETIA does not have these methods.

## Shared structure

With conditional independences alone, a search can find only the [[Markov-Equivalence]] class of the DAG. The members of this family add an assumption on the form of the [[Structural-Causal-Model]]. Then the direction of each edge becomes identifiable:

| Member | Model | Key fact |
|---|---|---|
| [[LiNGAM]] | linear, non-Gaussian noise | ICA identifies the mixing matrix up to order and scale |
| [[DirectLiNGAM]] | linear, non-Gaussian noise | an exogenous variable is independent of the residuals of the others |
| [[ANM]] | nonlinear, additive noise | the backward model has no independent noise in general |

The common test is an **asymmetry**: in the causal direction, the noise (residual) is independent of the cause. In the anticausal direction, it is not.

## Members

The table comes from the meta data of the entries (`python3 _tools/wiki.py build`).

<!-- members -->
| Entry | Kind | Summary | In ETIA-JAX | Text | Review |
|---|---|---|---|---|---|
| [Additive noise model](ANM) | algorithm | Orient X - Y as X -> Y when the residual of a nonlinear regression of Y on X is independent of X. | no | draft | ❌ |
| [[DirectLiNGAM]] | algorithm | A LiNGAM estimator that finds the causal order one variable at a time with independence measures. | no | draft | ❌ |
| [[LiNGAM]] | algorithm | Linear non-Gaussian acyclic models: independent component analysis finds a unique DAG. | no | draft | ❌ |
<!-- /members -->

## Relations to other families

- [[Family-Constraint-Based]] and [[Family-Score-Based]]: their CPDAG can be oriented further with a functional model.
- [[Family-CI-Tests]]: the residual tests use independence tests such as HSIC or [[KCI]].
- [[Family-Continuous-Optimization]]: [[SAM]] also uses distributional asymmetries.

## References

- Shimizu, S., Hoyer, P. O., Hyvärinen, A. and Kerminen, A. (2006). A linear non-Gaussian acyclic model for causal discovery. *Journal of Machine Learning Research* 7: 2003–2030. [JMLR](https://jmlr.org/papers/v7/shimizu06a.html)
- Hoyer, P. O., Janzing, D., Mooij, J. M., Peters, J. and Schölkopf, B. (2008). Nonlinear causal discovery with additive noise models. In *Advances in Neural Information Processing Systems 21 (NIPS)*, 689–696.
- Peters, J., Mooij, J. M., Janzing, D. and Schölkopf, B. (2014). Causal discovery with continuous additive noise models. *Journal of Machine Learning Research* 15: 2009–2053. [JMLR](https://jmlr.org/papers/v15/peters14a.html)
