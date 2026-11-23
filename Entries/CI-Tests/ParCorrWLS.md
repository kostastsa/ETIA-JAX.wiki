<!-- meta
title: ParCorrWLS
kind: CI test
group: Gaussian
jax: done (increment 2, `etia_jax.ci.ParCorrWLS`)
text: draft
-->

<sub>Tags: CI test · [Conditional independence tests](Family-CI-Tests) · Gaussian · ETIA-JAX: done (increment 2) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

ParCorr with weighted least squares residuals, for heteroskedastic data (tigramite).

## Assumptions

- Linear relations. The noise variance can change, for example with time.
- The variances are known, or a nearest-neighbor estimate gives them.

## Description

ParCorrWLS regresses Z out of X and Y with weighted least squares (WLS), not ordinary least squares. Thus it does not assume a constant noise variance. Then it tests the Pearson correlation of the two residuals with a Student t distribution and $n - |Z| - 2$ degrees of freedom (Tigramite 5.2, `ParCorrWLS`).

The weights are the inverse noise variances. When they are not known, the test estimates them with a k-nearest-neighbor regression of the squared residuals. The parameter `expert_knowledge` tells the test which kind of heteroskedasticity to model. The default is "time-dependent heteroskedasticity" with a window of 10 neighbors.

## Pseudo-code

```text
Input:  data X (n x p), indices x, y, set Z, window w
Output: statistic r, p-value

1  for target in (x, y):
2      e <- OLS residuals of target on Z
3      s2 <- moving estimate of e^2 over the w nearest time points
4      r_target <- WLS residuals of target on Z with weights 1 / s2
5  r <- Pearson correlation of r_x and r_y
6  return r, Student t p-value with n - |Z| - 2 degrees of freedom
```

## Properties

- With constant variance, the test is close to [[ParCorr]].
- With strong heteroskedasticity, ParCorr can have the wrong size. ParCorrWLS corrects this when the variance model is correct.

## In ETIA-JAX

**Status:** done (increment 2). Code: `etia_jax.ci.ParCorrWLS`.

- **Call.** `etia_jax.ci.ParCorrWLS(X).test(x, y, Z)`, with the tigramite default "time-dependent heteroskedasticity" (window 10).
- **Agreement with ETIA.** The p-values are the same as those of tigramite 5.2 (README, increment 2).

## References

- Runge, J. and contributors. *Tigramite: causal inference and causal discovery for time series* (Python package), version 5.2. [GitHub](https://github.com/jakobrunge/tigramite)

**Not verified.** Tigramite gives no paper for this test in its documentation. The description follows the docstring of the class.

## See also

[[ParCorr]] · [[RobustParCorr]] · [[FisherZ]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
