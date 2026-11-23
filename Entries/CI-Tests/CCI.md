<!-- meta
title: CCI
kind: CI test
group: Nonparametric
jax: done (increment 2, `etia_jax.ci`)
text: draft
-->

<sub>Tags: CI test · [Conditional independence tests](Family-CI-Tests) · Nonparametric · ETIA-JAX: done (increment 2) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

The conditional correlation independence test of Tetrad, for nonlinear and non-Gaussian data.

## Assumptions

- Additive noise. The test aims at nonlinear, non-Gaussian data where [[KCI]] is too slow (Ramsey 2014).

## Description

CCI has two steps (Ramsey 2014):

1. **Regression.** Regress X on Z and Y on Z with a nonparametric (kernel) regression, and keep the residuals $r_X$ and $r_Y$.
2. **Independence of the residuals.** Test whether $\mathrm{cov}(f(r_X), g(r_Y)) = 0$ for the functions f and g of a fixed basis. Each pair of basis functions gives a correlation and a z-test. The smallest p-value, with a correction for the number of pairs, gives the decision.

Ramsey reports that CCI is at least as accurate as KCI on small data sets and scales to much larger problems.

## Pseudo-code

```text
Input:  data, indices x, y, set Z, basis functions f_1..f_m
Output: statistic, p-value

1  r_x <- residuals of a kernel regression of x on Z
2  r_y <- residuals of a kernel regression of y on Z
3  for each pair (f_a, f_b) of basis functions:
4      c_ab <- correlation of f_a(r_x) and f_b(r_y);  p_ab <- z-test of c_ab
5  return the most significant pair, with a correction for m^2 tests
```

## Properties

- The cost is $O(n^2)$ for the kernel regressions, much less than the $O(n^3)$ of [[KCI]].
- The test depends on the bandwidth of the kernel regression and on the choice of basis.

## In ETIA-JAX

**Status:** done (increment 2). Code: `etia_jax.ci`.

- **Call.** `etia_jax.ci.CCI(X).test(x, y, Z)`. ETIA name: `cci`.
- **Two modes.** With `tetrad_compat=True`, the p-values are the same as those of Tetrad 7.6.5 `IndTestConditionalCorrelation` (README, increment 2).
- **Tetrad defects (kept only in `tetrad_compat` mode).** The kernel distance uses the rows (x, z1, ..., z(k−1)) in place of (z1, ..., zk). Thus the regression of x on Z partly uses x itself and omits the last variable of Z. The correlation of the standardized basis values also divides by n − 1 in place of n (README, increment 2).

## References

- Ramsey, J. D. (2014). A scalable conditional independence test for nonlinear, non-Gaussian data. arXiv preprint. [arXiv:1401.5031](https://arxiv.org/abs/1401.5031)

**Not verified.** The text extract of Ramsey (2014) is poor (the PDF uses unusual spacing). The two-step description follows the abstract and the ETIA-JAX code. I could not check the exact basis and the multiple-test correction in the paper.

## See also

[[KCI]] · [[GPDC]] · [[CMIknn]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
