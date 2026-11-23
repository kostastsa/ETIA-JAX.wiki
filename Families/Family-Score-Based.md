<!-- meta
title: Scores and score-based search
-->

## Summary

Scores that give a number to a graph for the data, and searches that find a graph with a high score. FGES gives a CPDAG.

## Shared structure

A score-based method has two parts.

1. **A score** $S(G, D)$ that measures how well a DAG $G$ explains the data $D$. The scores of this family have three properties (Chickering 2002, p. 512 and p. 519):
   - *decomposable*: $S(G, D) = \sum_X s(X, \mathrm{Pa}_G(X))$, so a local change needs only local scores,
   - *score equivalent*: Markov equivalent DAGs get the same score,
   - *consistent*: in the large sample limit, the generating model gets the highest score among the models with the fewest parameters.
2. **A search** over graphs, equivalence classes or variable orders:
   - [[FGES]] (GES): greedy insertions, then greedy deletions, over CPDAGs,
   - [[GRaSP]] and [[BOSS]]: greedy moves over orders of the variables.

The scores differ in the model of the data:

| Score | Data | Model |
|---|---|---|
| [[SEM-BIC]] | continuous | linear Gaussian |
| [[BDeu]] | discrete | multinomial, Bayesian (Dirichlet) |
| [[Discrete-BIC]] | discrete | multinomial, BIC |
| [[CG-BIC]] | mixed | conditional Gaussian |
| [[DG-BIC]] | mixed | Gaussian on an indicator embedding |

All searches of the family assume [[Causal-Sufficiency]] and give a [[CPDAG]].

## Members

The table comes from the meta data of the entries (`python3 _tools/wiki.py build`).

<!-- members -->
### Scores

| Entry | Kind | Summary | In ETIA-JAX | Text | Review |
|---|---|---|---|---|---|
| [BDeu score](BDeu) | score | The Bayesian Dirichlet equivalent uniform score for discrete data. | done (inc. 5) | draft | ❌ |
| [Conditional Gaussian score](CG-BIC) | score | The BIC score of the conditional Gaussian model for mixed data. | done (inc. 5) | draft | ❌ |
| [Degenerate Gaussian score](DG-BIC) | score | The BIC score of the degenerate Gaussian embedding of mixed data. | done (inc. 5) | draft | ❌ |
| [Discrete BIC score](Discrete-BIC) | score | The BIC score of a multinomial model for discrete data. | done (inc. 5) | draft | ❌ |
| [SEM BIC score](SEM-BIC) | score | The BIC score of a linear-Gaussian structural equation model. | done (inc. 5) | draft | ❌ |

### Searches

| Entry | Kind | Summary | In ETIA-JAX | Text | Review |
|---|---|---|---|---|---|
| [[BOSS]] | algorithm | Best order score search: a search over variable orders with grow-shrink trees. | no | draft | ❌ |
| [[FGES]] | algorithm | Fast greedy equivalence search: add edges, then remove edges, in the space of CPDAGs. | done (inc. 5) | draft | ❌ |
| [[GRaSP]] | algorithm | Greedy relaxations of the sparsest permutation: a search over variable orders. | no | draft | ❌ |
<!-- /members -->

## Relations to other families

- [[Family-CI-Tests]]: several scores have a test with the same likelihood ([[CG-LRT]], [[DG-LRT]], [[FisherZ]]).
- [[Family-Constraint-Based]]: PC and GES find the same equivalence class in the large sample limit, with CI tests or with a score.
- [[Family-Hybrid]]: [[GFCI]] starts from the FGES pattern. [[MMHC]] uses a score to orient a skeleton.
- [[Family-Continuous-Optimization]]: [[NOTEARS]] optimizes a penalized score over weighted graphs with a smooth acyclicity constraint.

## References

- Chickering, D. M. (2002). Optimal structure identification with greedy search. *Journal of Machine Learning Research* 3: 507–554. [JMLR](https://jmlr.org/papers/v3/chickering02b.html)
- Heckerman, D., Geiger, D. and Chickering, D. M. (1994). Learning Bayesian networks: the combination of knowledge and statistical data. In *Proceedings of the 10th Conference on Uncertainty in Artificial Intelligence (UAI)*, 293–301. Journal version: *Machine Learning* 20 (1995): 197–243. [arXiv:1302.6815](https://arxiv.org/abs/1302.6815)
- Ramsey, J., Glymour, M., Sanchez-Romero, R. and Glymour, C. (2017). A million variables and more: the Fast Greedy Equivalence Search algorithm for learning high-dimensional graphical causal models, with an application to functional magnetic resonance images. *International Journal of Data Science and Analytics* 3(2): 121–129. [doi:10.1007/s41060-016-0032-z](https://doi.org/10.1007/s41060-016-0032-z)
