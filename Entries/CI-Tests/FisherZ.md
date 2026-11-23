<!-- meta
title: Fisher z test
kind: CI test
group: Gaussian
jax: done (increment 2, `etia_jax.ci.FisherZ`)
text: draft
-->

<sub>Tags: CI test · [Conditional independence tests](Family-CI-Tests) · Gaussian · ETIA-JAX: done (increment 2) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

A test of zero partial correlation with the Fisher z transform, for linear-Gaussian data.

## Assumptions

- The variables have a joint Gaussian distribution, or the relations are linear and the sample is large.
- Under this assumption, X and Y are independent given Z if and only if the partial correlation $\rho_{XY\cdot Z}$ is zero.
- The rows are independent and identically distributed.

## Description

The test estimates the partial correlation $r = \hat\rho_{XY\cdot Z}$ from the sample correlation matrix. Then it applies the Fisher z transform:

$$
z(r) = \tfrac{1}{2}\log\frac{1+r}{1-r} = \operatorname{artanh}(r).
$$

Under the null hypothesis $\rho_{XY\cdot Z} = 0$, the statistic $\sqrt{n - |Z| - 3}\, z(r)$ has an approximate standard normal distribution. The p-value is two-sided.

The transform makes the variance of the estimate approximately constant. Fisher gave the distribution of the sample correlation in 1915 (Fisher 1915) and the z transform in 1921 (Fisher 1921). For a partial correlation, the sample size decreases by the size of the conditioning set (Fisher 1924).

The test is the standard CI test of the PC algorithm for Gaussian data. Kalisch and Bühlmann use it in their consistency proof for the PC algorithm in high dimensions (Kalisch and Bühlmann 2007).

## Pseudo-code

```text
Input:  data matrix X (n rows, p columns), indices x, y, set Z, level alpha
Output: statistic, p-value, decision

1  C   <- correlation matrix of X
2  S   <- the submatrix of C for the rows and columns (x, y, Z)
3  P   <- inverse of S
4  r   <- -P[x, y] / sqrt(P[x, x] * P[y, y])        # partial correlation
5  k   <- |Z|
6  t   <- sqrt(n - k - 3) * 0.5 * log((1 + r) / (1 - r))
7  p   <- 2 * (1 - Phi(|t|))                         # Phi: standard normal CDF
8  return t, p, (p > alpha)                          # True: accept independence
```

## Properties

- **Cost.** One correlation matrix for all queries. Each query inverts a matrix of size $|Z| + 2$.
- **Validity.** The normal approximation is good for $n - |Z|$ large. For non-Gaussian data, the test can have the wrong size.
- **Power.** The test finds only linear dependence. A nonlinear dependence with zero partial correlation gives no rejection.

## Variants

- [[ParCorr]] uses the same partial correlation with a Student t distribution and $n - 2 - |Z|$ degrees of freedom.
- [[RobustParCorr]] transforms each variable to normal scores first.
- [[ParCorrWLS]] uses weighted least squares residuals.

## In ETIA-JAX

**Status:** done (increment 2). Code: `etia_jax.ci.FisherZ`.

- **Module.** `etia_jax.ci.FisherZ(X).test(x, y, Z)` gives the statistic and the p-value. `test_batch(xs, ys, Zs)` answers many queries with one `jax.vmap` call.
- **Origin in ETIA.** Tetrad 7.6.5 `IndTestFisherZ`. The p-values of ETIA-JAX and of ETIA agree to $10^{-6}$ (README, increment 2).
- **Used by.** [[PC]], [[CPC]], [[FCI]] and the other constraint-based searches.

## References

- Fisher, R. A. (1915). Frequency distribution of the values of the correlation coefficient in samples from an indefinitely large population. *Biometrika* 10(4): 507–521. [doi:10.2307/2331838](https://doi.org/10.2307/2331838)
- Fisher, R. A. (1921). On the "probable error" of a coefficient of correlation deduced from a small sample. *Metron* 1: 3–32. [Adelaide digital library](https://hdl.handle.net/2440/15169)
- Fisher, R. A. (1924). The distribution of the partial correlation coefficient. *Metron* 3: 329–332. [Adelaide digital library](https://hdl.handle.net/2440/15182)
- Kalisch, M. and Bühlmann, P. (2007). Estimating high-dimensional directed acyclic graphs with the PC-algorithm. *Journal of Machine Learning Research* 8: 613–636. [JMLR](https://jmlr.org/papers/v8/kalisch07a.html)

**Not verified.** The bibliographic data of the three Fisher papers come from library records. The sources do not agree if the z transform first appears in the 1915 paper or in the 1921 paper.

## See also

[[d-separation]] · [[Faithfulness]] · [[Family-CI-Tests]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
