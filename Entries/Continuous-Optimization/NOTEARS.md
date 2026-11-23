<!-- meta
title: NOTEARS
kind: algorithm
jax: in progress (increment 7, `etia_jax.search.notears.notears`)
text: draft
-->

<sub>Tags: algorithm · [Continuous optimization](Family-Continuous-Optimization) · ETIA-JAX: in progress (increment 7) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

A linear SEM fitted with an augmented Lagrangian method and the acyclicity function h(W) = tr(exp(W∘W)) - d.

## Assumptions

- A linear [[Structural-Causal-Model]] $X = W^\top X + \varepsilon$ and [[Causal-Sufficiency]].
- The least-squares loss works best when the noise variances are equal. NOTEARS has no formal guarantee to find the global optimum.

## Description

Score-based search over DAGs is a combinatorial problem. NOTEARS turns it into a continuous program over a weighted adjacency matrix $W \in \mathbb{R}^{d \times d}$ (Zheng et al. 2018):

$$
\min_W \ \tfrac{1}{2n}\lVert X - XW \rVert_F^2 + \lambda \lVert W \rVert_1
\quad \text{subject to} \quad h(W) = 0.
$$

**Acyclicity function.** $W$ is a DAG if and only if $h(W) = \mathrm{tr}\bigl(e^{W \circ W}\bigr) - d = 0$, where $\circ$ is the elementwise product and $e^A$ the matrix exponential. The gradient is $\nabla h(W) = (e^{W \circ W})^\top \circ 2W$ (Zheng et al. 2018, Theorem 1). Thus $h$ is smooth, and a gradient method can use it.

**Augmented Lagrangian.** NOTEARS solves the equality-constrained program with the augmented Lagrangian method. Each outer step minimizes $F(W) + \frac{\rho}{2} h(W)^2 + \alpha h(W)$ with a quasi-Newton method, then increases $\alpha$ and, if necessary, $\rho$. At the end, it removes the weights with $|W_{ij}|$ below a threshold $\omega$ (Zheng et al. 2018, Algorithm 1).

## Pseudo-code

```text
Input:  data X (n x d), lambda, threshold omega, h_tol, rho_max
Output: weighted DAG W

1  W <- 0;  alpha <- 0;  rho <- 1
2  repeat
3      W_new <- argmin_W  loss(W) + lambda |W|_1 + rho/2 h(W)^2 + alpha h(W)    # L-BFGS
4      while h(W_new) > 0.25 h(W) and rho < rho_max:  rho <- 10 rho;  solve step 3 again
5      W <- W_new;  alpha <- alpha + rho h(W)
6  until h(W) <= h_tol or rho >= rho_max
7  set W[i, j] <- 0 where |W[i, j]| < omega
8  return W
```

## Properties

- The method is simple to implement with standard numerical solvers (Zheng et al. 2018, Section 4).
- The program is not convex. Thus the result can be a local optimum.
- The result depends on the scale of the variables. With standardized data, the performance often drops.

## In ETIA-JAX

**Status:** in progress (increment 7). Code: `etia_jax.search.notears.notears`.

- **Call.** `etia_jax.search.notears.notears(X, ...)`. ETIA calls `from_pandas` of causalnex 0.12.2. ETIA-JAX does the same augmented Lagrangian loop. The inner problem uses an L-BFGS solver of optax with the stop rules of scipy L-BFGS-B, and a closed-form gradient. It runs on the CPU by default (`device="cpu"`) (README, increment 7).
- **Agreement with ETIA.** On 16 of 17 datasets, the scores agree to 1e-3, and ETIA's graph is the same at each threshold of ETIA's grid. On one dataset, ETIA-JAX ends in another local optimum (README, increment 7).
- **Speed.** With 20 and 30 variables, causalnex takes 2.5 to 9 minutes and ETIA-JAX takes 1 to 6 seconds.
- **ETIA and causalnex behavior (kept only in `etia_compat` mode).** ETIA gives only `threshold` to causalnex. causalnex does not center the data. At threshold 0, ETIA makes a complete DAG. The default mode centers the data and removes the smallest weight on each cycle (README, increment 7).

## References

- Zheng, X., Aragam, B., Ravikumar, P. and Xing, E. P. (2018). DAGs with NO TEARS: continuous optimization for structure learning. In *Advances in Neural Information Processing Systems 31 (NeurIPS)*. [arXiv:1803.01422](https://arxiv.org/abs/1803.01422)

## See also

[[DAGMA]] · [[GOLEM]] · [[SAM]] · [[SEM-BIC]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
