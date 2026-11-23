<!-- meta
title: DirectLiNGAM
kind: algorithm
jax: no
text: draft
-->

<sub>Tags: algorithm · [Functional causal models](Family-Functional-Models) · ETIA-JAX: no · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

A LiNGAM estimator that finds the causal order one variable at a time with independence measures.

## Assumptions

- The same as [[LiNGAM]]: linear, acyclic, independent non-Gaussian noise, no latent confounders.

## Description

In a LiNGAM, at least one observed variable is **exogenous**: it has no parents and equals its own noise term (Shimizu et al. 2011, Section 2). An exogenous variable is independent of the residuals of the regressions of all other variables on it.

DirectLiNGAM finds the causal order without ICA (Shimizu et al. 2011, Section 3):

1. For each candidate variable, regress every other variable on it, and measure the dependence between the candidate and each residual (a kernel-based independence measure).
2. Take the candidate with the smallest total dependence as the next variable in the order.
3. Replace the other variables by their residuals and repeat.

After the order is known, the coefficients come from regressions of each variable on its predecessors, with pruning.

## Pseudo-code

```text
Input:  data X
Output: causal order K and coefficients B

1  U <- all variables;  K <- empty list;  R <- X
2  while U is not empty:
3      for each m in U:  score(m) <- sum over i in U, i != m of dependence(R_m, residual(R_i on R_m))
4      m* <- argmin score;  append m* to K
5      for each i in U \ {m*}:  R_i <- residual(R_i on R_{m*})
6      remove m* from U
7  B <- regressions of each variable on its predecessors in K (with pruning)
8  return K, B
```

## Properties

- DirectLiNGAM converges in a fixed number of steps, if the model assumptions hold and the sample is large. It needs no initial guess and no step size (Shimizu et al. 2011, abstract).
- The cost grows with the number of pairwise regressions and kernel measures, about $O(n p^3)$ for p variables.

## In ETIA-JAX

**Status:** not in ETIA-JAX and not planned. ETIA does not have this item.

The ETIA paper lists Direct-LiNGAM among the algorithms of its causal learning module (Biza et al. 2025, Table 1, p. 70). The ETIA code that ETIA-JAX ports has no LiNGAM.

## References

- Shimizu, S., Inazumi, T., Sogawa, Y., Hyvärinen, A., Kawahara, Y., Washio, T., Hoyer, P. O. and Bollen, K. (2011). DirectLiNGAM: a direct method for learning a linear non-Gaussian structural equation model. *Journal of Machine Learning Research* 12: 1225–1248. [JMLR](https://jmlr.org/papers/v12/shimizu11a.html)
- Biza, K., Ntroumpogiannis, A., Triantafillou, S. and Tsamardinos, I. (2025). ETIA: Towards an automated causal discovery pipeline. In *Discovery Science (DS 2024)*, LNAI 15244, 65–80. Springer. [doi:10.1007/978-3-031-78980-9_5](https://doi.org/10.1007/978-3-031-78980-9_5)

## See also

[[LiNGAM]] · [[ANM]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
