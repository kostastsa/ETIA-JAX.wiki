<!-- meta
title: Feature selection
-->

## Summary

Methods that find a small set of predictors of a target, as an approximation of its Markov blanket (the AFS module of ETIA).

## Shared structure

Under faithfulness, the [[Markov-Blanket]] of a target is the smallest set of features for an optimal predictive model. The members estimate it with CI tests:

- **Forward phase.** Add the variable with the strongest dependence on the target given the selected set.
- **Pruning.** Remove variables that become independent of the target ([[FBED]] already in the forward phase: early dropping).
- **Backward phase.** Remove variables that are independent of the target given the other selected variables.

[[IAMB]] grows and shrinks the set. [[FBED]] adds early dropping and several runs. [[SES]] keeps groups of statistically equivalent variables, and gives several signatures. ETIA's AFS module uses FBED and SES, with [[Predictive-Models]] and 5-fold cross-validation (Biza et al. 2025).

## Members

The table comes from the meta data of the entries (`python3 _tools/wiki.py build`).

<!-- members -->
| Entry | Kind | Summary | In ETIA-JAX | Text | Review |
|---|---|---|---|---|---|
| [[FBED]] | algorithm | Forward-backward selection with early dropping. | planned (inc. 8) | draft | ❌ |
| [[IAMB]] | algorithm | Incremental association Markov blanket: grow then shrink a candidate Markov blanket with CI tests. | no | draft | ❌ |
| [Markov blanket](Markov-Blanket) | concept | The smallest set of variables that makes a target independent of all the other variables. |  | draft | ❌ |
| [Predictive models](Predictive-Models) | procedure | The regressors and classifiers that ETIA uses to measure the predictive value of a feature set or a graph. | planned (inc. 8) | draft | ❌ |
| [[SES]] | algorithm | Statistically equivalent signatures: a search for several equivalent Markov blankets. | planned (inc. 8) | draft | ❌ |
<!-- /members -->

## Relations to other families

- [[Family-CI-Tests]]: all members use CI tests suited to the type of the target.
- [[Family-Tuning-Validation]]: [[OCT]] uses Markov blankets to rank causal graphs.
- [[Family-Hybrid]]: MMPC, the local search of [[MMHC]], finds the parents and children of a target.

## References

- Borboudakis, G. and Tsamardinos, I. (2019). Forward-backward selection with early dropping. *Journal of Machine Learning Research* 20(8): 1–39. [arXiv:1705.10770](https://arxiv.org/abs/1705.10770)
- Lagani, V., Athineou, G., Farcomeni, A., Tsagris, M. and Tsamardinos, I. (2017). Feature selection with the R package MXM: discovering statistically equivalent feature subsets. *Journal of Statistical Software* 80(7): 1–25. [doi:10.18637/jss.v080.i07](https://doi.org/10.18637/jss.v080.i07)
- Aliferis, C. F., Statnikov, A., Tsamardinos, I., Mani, S. and Koutsoukos, X. D. (2010). Local causal and Markov blanket induction for causal discovery and feature selection for classification. Part I: algorithms and empirical evaluation. *Journal of Machine Learning Research* 11: 171–234. [JMLR](https://jmlr.org/papers/v11/aliferis10a.html)
- Biza, K., Ntroumpogiannis, A., Triantafillou, S. and Tsamardinos, I. (2025). ETIA: Towards an automated causal discovery pipeline. In *Discovery Science (DS 2024)*, LNAI 15244, 65–80. Springer. [doi:10.1007/978-3-031-78980-9_5](https://doi.org/10.1007/978-3-031-78980-9_5)
