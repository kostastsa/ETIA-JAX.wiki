<!-- meta
title: DAGMA
kind: algorithm
jax: no
text: draft
-->

<sub>Tags: algorithm · [Continuous optimization](Family-Continuous-Optimization) · ETIA-JAX: no · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

Continuous structure learning with a log-determinant acyclicity function.

## Assumptions

- The same model class as [[NOTEARS]] (linear SEM, or a nonlinear version with neural networks).

## Description

DAGMA replaces the matrix exponential of NOTEARS with a **log-determinant** acyclicity function (Bello et al. 2022, Theorem 1):

$$
h^s_{\mathrm{ldet}}(W) = -\log\det(sI - W \circ W) + d \log s,
$$

defined on the set $\mathbb{W}^s = \{W : s > \rho(W \circ W)\}$ where $\rho$ is the spectral radius. On this set, $sI - W \circ W$ is an M-matrix, and $h^s_{\mathrm{ldet}}(W) = 0$ if and only if $W$ is a DAG.

DAGMA follows a **central path**, as in barrier methods. Each point of the path is the solution of an unconstrained problem with the acyclicity function as a regularizer. A decreasing weight $\mu$ on the score moves the solutions toward the set of DAGs (Bello et al. 2022, Section 4).

## Pseudo-code

```text
Input:  data X, sparsity lambda, values s_t, weights mu_t (decreasing)
Output: weighted DAG W

1  W <- 0
2  for t = 1, 2, ..., T:
3      W <- argmin over W in W^{s_t} of  mu_t (loss(W) + lambda |W|_1) + h_ldet^{s_t}(W)   # gradient steps from the last W
4  set small weights to 0
5  return W
```

## Properties

- The log-det function has better-behaved gradients than the exponential for large weights. Bello et al. report faster runs and better accuracy than NOTEARS in their experiments.
- The program is still not convex.

## In ETIA-JAX

**Status:** not in ETIA-JAX and not planned. ETIA does not have this item.

DAGMA fits the optax code of the NOTEARS implementation of ETIA-JAX.

## References

- Bello, K., Aragam, B. and Ravikumar, P. (2022). DAGMA: learning DAGs via M-matrices and a log-determinant acyclicity characterization. In *Advances in Neural Information Processing Systems 35 (NeurIPS)*. [arXiv:2209.08037](https://arxiv.org/abs/2209.08037)

## See also

[[NOTEARS]] · [[GOLEM]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
