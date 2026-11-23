<!-- meta
title: Continuous optimization
-->

## Summary

Searches that find a weighted DAG with continuous optimization and a smooth acyclicity constraint or a neural model.

## Shared structure

The members replace the combinatorial search over graphs with the optimization of a weighted adjacency matrix $W$:

$$
\min_W\ \mathrm{loss}(W; X) + \lambda \lVert W \rVert_1 \quad \text{with} \quad h(W) = 0 \ \text{(or a penalty on } h(W)).
$$

The function $h$ is zero exactly for DAGs and is smooth. The members differ in three parts:

| Member | Loss | Acyclicity | Method |
|---|---|---|---|
| [[NOTEARS]] | least squares | $\mathrm{tr}(e^{W \circ W}) - d$ | augmented Lagrangian, L-BFGS |
| [[GOLEM]] | Gaussian likelihood | same $h$, as a soft penalty | unconstrained, Adam |
| [[DAGMA]] | least squares (or neural) | $-\log\det(sI - W \circ W) + d \log s$ | central path |
| [[SAM]] | adversarial (neural generators) | NOTEARS penalty on the masks | stochastic gradient descent |

All members assume [[Causal-Sufficiency]]. The programs are not convex, so the results can be local optima. A threshold on the weights gives the final graph.

## Members

The table comes from the meta data of the entries (`python3 _tools/wiki.py build`).

<!-- members -->
| Entry | Kind | Summary | In ETIA-JAX | Text | Review |
|---|---|---|---|---|---|
| [[DAGMA]] | algorithm | Continuous structure learning with a log-determinant acyclicity function. | no | draft | ❌ |
| [[GOLEM]] | algorithm | A likelihood-based continuous structure learning method with soft acyclicity constraints. | no | draft | ❌ |
| [[NOTEARS]] | algorithm | A linear SEM fitted with an augmented Lagrangian method and the acyclicity function h(W) = tr(exp(W∘W)) - d. | in progress (inc. 7) | draft | ❌ |
| [[SAM]] | algorithm | Structural agnostic modeling: adversarial training of one generator per variable with a sparse and acyclic graph. | in progress (inc. 7) | draft | ❌ |
<!-- /members -->

## Relations to other families

- [[Family-Score-Based]]: the loss with the sparsity penalty plays the role of a score.
- [[Family-Functional-Models]]: SAM uses distributional asymmetries, like the functional models.
- [[Graph-Metrics]]: the weights of SAM and NOTEARS allow an AUROC against the correct graph.

## References

- Zheng, X., Aragam, B., Ravikumar, P. and Xing, E. P. (2018). DAGs with NO TEARS: continuous optimization for structure learning. In *Advances in Neural Information Processing Systems 31 (NeurIPS)*. [arXiv:1803.01422](https://arxiv.org/abs/1803.01422)
- Kalainathan, D., Goudet, O., Guyon, I., Lopez-Paz, D. and Sebag, M. (2022). Structural agnostic modeling: adversarial learning of causal graphs. *Journal of Machine Learning Research* 23(219): 1–62. [JMLR](https://jmlr.org/papers/v23/19-529.html)
