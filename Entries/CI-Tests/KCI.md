<!-- meta
title: KCI
kind: CI test
group: Nonparametric
jax: no
text: draft
-->

<sub>Tags: CI test · [Conditional independence tests](Family-CI-Tests) · Nonparametric · ETIA-JAX: no · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

The kernel conditional independence test.

## Assumptions

- Continuous variables. No assumption on the functional form of the dependence.

## Description

KCI uses a characterization of conditional independence in reproducing kernel Hilbert spaces. Take characteristic kernels. Then X and Y are independent given Z if and only if the partial cross-covariance operator of $(X, Z)$ and $Y$ given Z is zero (Zhang et al. 2011).

The statistic uses the centralized kernel matrices of $\ddot X = (X, Z)$, Y and Z. The test regresses the kernel matrices of $\ddot X$ and Y on Z (kernel ridge regression) and computes $T = \frac{1}{n}\mathrm{tr}(\tilde K_{\ddot X \mid Z} \tilde K_{Y \mid Z})$. Under the null hypothesis, T is asymptotically a weighted sum of chi-square variables. The weights come from the eigenvalues of the matrices. A Gamma approximation of this distribution gives a fast p-value (Zhang et al. 2011, Sections 3 and 4).

## Pseudo-code

```text
Input:  data, indices x, y, set Z, kernel widths, ridge eps
Output: statistic, p-value

1  K_xz, K_y, K_z <- centralized Gaussian kernel matrices of (x, Z), y, Z
2  R <- eps * (K_z + eps * I)^{-1}                # kernel ridge projection off Z
3  A <- R K_xz R;  B <- R K_y R
4  T <- trace(A B) / n
5  fit a Gamma distribution to the null with the mean and variance from A, B
6  return T, 1 - F_Gamma(T)
```

## Properties

- KCI is consistent against general alternatives with characteristic kernels.
- The cost is $O(n^3)$ for the matrix inversions. Thus KCI is slow for large n. [[CCI]] and random-feature versions aim to reduce this cost.

## In ETIA-JAX

**Status:** not in ETIA-JAX and not planned. ETIA does not have this item.

KCI is a candidate for a later increment. Its kernel matrices and traces fit batched JAX code on the GPU.

## References

- Zhang, K., Peters, J., Janzing, D. and Schölkopf, B. (2011). Kernel-based conditional independence test and application in causal discovery. In *Proceedings of the 27th Conference on Uncertainty in Artificial Intelligence (UAI)*, 804–813. [arXiv:1202.3775](https://arxiv.org/abs/1202.3775)

## See also

[[CCI]] · [[GPDC]] · [[CMIknn]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
