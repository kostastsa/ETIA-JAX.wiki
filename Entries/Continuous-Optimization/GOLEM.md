<!-- meta
title: GOLEM
kind: algorithm
jax: no
text: draft
-->

<sub>Tags: algorithm · [Continuous optimization](Family-Continuous-Optimization) · ETIA-JAX: no · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

A likelihood-based continuous structure learning method with soft acyclicity constraints.

## Assumptions

- A linear Gaussian SEM, with equal noise variances (GOLEM-EV) or non-equal variances (GOLEM-NV).

## Description

GOLEM ("Gradient-based Optimization of dag-penalized Likelihood for learning linEar dag Models") uses the Gaussian log-likelihood of a linear SEM in place of the least-squares loss of NOTEARS (Ng et al. 2020). The objective is

$$
S(B) = \mathcal{L}(B; X) + \lambda_1 \lVert B \rVert_1 + \lambda_2\, h(B),
$$

where $\mathcal{L}$ is the negative log-likelihood (equal or non-equal variances) and $h$ is the NOTEARS acyclicity function (Ng et al. 2020, Equation 3).

The main result is that **soft** penalties are enough. Under assumptions, a maximum likelihood estimator with a sparsity penalty gives a DAG equivalent to the true DAG in the large sample limit. It needs no hard acyclicity constraint (Ng et al. 2020, Theorems 1 and 2). Thus GOLEM solves an unconstrained problem.

## Pseudo-code

```text
Input:  data X, lambda_1, lambda_2, threshold
Output: weighted DAG B

1  B <- 0
2  minimize  L(B; X) + lambda_1 |B|_1 + lambda_2 h(B)  with Adam
3  set |B[i, j]| < threshold to 0
4  return B
```

## Properties

- The unconstrained problem is simpler to solve than the augmented Lagrangian of NOTEARS.
- With equal noise variances, the true DAG is identifiable, and GOLEM-EV can find it.

## In ETIA-JAX

**Status:** not in ETIA-JAX and not planned. ETIA does not have this item.

## References

- Ng, I., Ghassami, A. and Zhang, K. (2020). On the role of sparsity and DAG constraints for learning linear DAGs. In *Advances in Neural Information Processing Systems 33 (NeurIPS)*. [arXiv:2006.10201](https://arxiv.org/abs/2006.10201)

## See also

[[NOTEARS]] · [[DAGMA]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
