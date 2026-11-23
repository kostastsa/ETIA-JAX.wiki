<!-- meta
title: Hybrid search
-->

## Summary

Searches that use a score and conditional independence tests together.

## Shared structure

A hybrid search uses each tool for the step where it is strongest:

- **Score first, tests next.** [[GFCI]] starts from the pattern of [[FGES]]. Then CI tests remove extra edges, and the FCI steps permit latent confounders (Ogarrio et al. 2016).
- **Tests first, score next.** [[MMHC]] finds the skeleton with CI tests (MMPC). Then a score-based hill-climbing search orients it inside the skeleton (Tsamardinos et al. 2006).

The two orders give different strengths. A score is accurate for orientations on small samples. CI tests give local, fast skeleton decisions and allow latent variables.

## Members

The table comes from the meta data of the entries (`python3 _tools/wiki.py build`).

<!-- members -->
| Entry | Kind | Summary | In ETIA-JAX | Text | Review |
|---|---|---|---|---|---|
| [[GFCI]] | algorithm | Greedy FCI: FGES gives the first skeleton and colliders, then the FCI steps make a PAG. | done (inc. 5) | draft | ❌ |
| [[MMHC]] | algorithm | Max-min hill climbing: MMPC finds the skeleton, then a hill-climbing search orients it. | no | draft | ❌ |
<!-- /members -->

## Relations to other families

- [[Family-Score-Based]] and [[Family-Constraint-Based]]: each hybrid method combines one member of each family.
- [[Family-Time-Series]]: [[SVAR-GFCI]] is the time-series version of GFCI.
- [[Family-Feature-Selection]]: MMPC, the skeleton phase of MMHC, is a local search for the parents and children of a target.

## References

- Ogarrio, J. M., Spirtes, P. and Ramsey, J. (2016). A hybrid causal search algorithm for latent variable models. In *Proceedings of the 8th International Conference on Probabilistic Graphical Models (PGM)*, PMLR 52: 368–379. [PMLR](https://proceedings.mlr.press/v52/ogarrio16.html)
- Tsamardinos, I., Brown, L. E. and Aliferis, C. F. (2006). The max-min hill-climbing Bayesian network structure learning algorithm. *Machine Learning* 65(1): 31–78. [doi:10.1007/s10994-006-6889-7](https://doi.org/10.1007/s10994-006-6889-7)
