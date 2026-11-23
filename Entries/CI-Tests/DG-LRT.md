<!-- meta
title: Degenerate Gaussian LRT
kind: CI test
group: Mixed
jax: done (increment 2, `etia_jax.ci.DGLrt`)
text: draft
-->

<sub>Tags: CI test · [Conditional independence tests](Family-CI-Tests) · Mixed · ETIA-JAX: done (increment 2) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

A likelihood-ratio test for mixed data that embeds the discrete variables as indicators in a Gaussian model (Tetrad).

## Assumptions

- After the embedding, the variables are treated as jointly Gaussian. This is an approximation for the discrete variables.

## Description

The **degenerate Gaussian** (DG) approach replaces each discrete variable with K categories by its one-hot indicator vector. The full indicator vector has a degenerate distribution (its entries sum to 1). Thus the last indicator of each one-hot vector is removed, and the remaining columns are treated as jointly Gaussian with the continuous variables (Andrews et al. 2019, Section 3, p. 8).

The test then compares two linear Gaussian models of the embedded columns of X: X given $\{Y\} \cup Z$ against X given Z. The statistic is twice the log-likelihood difference, with a chi-square null distribution. The degrees of freedom are the difference of the numbers of parameters.

**Why the embedding values do not matter.** An affine transformation of the embedded values of a discrete variable does not change the order of the DG scores (Andrews et al. 2019, Lemma 1, p. 9). Thus the choice of the indicator coding does not change the search.

## Pseudo-code

```text
Input:  mixed data, indices x, y, set Z
Output: statistic, p-value

1  E <- embedding: continuous columns as they are, each discrete column as
        one-hot indicators without one category
2  Sx, Sy, SZ <- the embedded column blocks of x, y, Z
3  l_full    <- Gaussian log-likelihood of Sx given Sy + SZ
4  l_reduced <- Gaussian log-likelihood of Sx given SZ
5  stat <- 2 * (l_full - l_reduced);  df <- |Sx| * |Sy|
6  return stat, 1 - F_chi2(stat; df)
```

## Properties

- The test is fast: it needs only the covariance matrix of the embedded data.
- It finds only dependence that is linear in the indicators and the continuous variables.

## In ETIA-JAX

**Status:** done (increment 2). Code: `etia_jax.ci.DGLrt`.

- **Call.** `etia_jax.ci.DGLrt(X, kinds).test(x, y, Z)`. ETIA name: `dg_lrt`.
- **Two modes.** The default drops the smallest category. With `tetrad_compat=True`, the test gives the same p-values as Tetrad 7.6.5 `IndTestDegenerateGaussianLrt`.
- **Tetrad defects (kept only in `tetrad_compat` mode).** The covariance uses a mean of sum / (n − 1) with a divisor n. Tetrad drops the indicator of the category that appears first latest in the row order (README, increment 2).

## References

- Andrews, B., Ramsey, J. and Cooper, G. F. (2019). Learning high-dimensional directed acyclic graphs with mixed data-types. In *Proceedings of the 2019 ACM SIGKDD Workshop on Causal Discovery*, PMLR 104: 4–21. [PMLR](https://proceedings.mlr.press/v104/andrews19a.html)

## See also

[[CG-LRT]] · [[DG-BIC]] · [[RegressionCI]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
