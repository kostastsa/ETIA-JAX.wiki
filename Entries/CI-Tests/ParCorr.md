<!-- meta
title: ParCorr
kind: CI test
group: Gaussian
jax: done (increment 2, `etia_jax.ci.ParCorr`)
text: draft
-->

<sub>Tags: CI test · [Conditional independence tests](Family-CI-Tests) · Gaussian · ETIA-JAX: done (increment 2) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

A test of zero partial correlation with a Student t distribution (tigramite).

## Assumptions

- Linear relations and Gaussian (or approximately Gaussian) noise, as for [[FisherZ]].
- Independent rows. For time series, tigramite uses the rows of a lagged matrix.

## Description

To test $X \perp Y \mid Z$, ParCorr regresses Z out of X and Y with ordinary least squares, $X = Z\beta_X + \varepsilon_X$ and $Y = Z\beta_Y + \varepsilon_Y$. The statistic is the Pearson correlation $r = \rho(r_X, r_Y)$ of the two residual vectors. This is the partial correlation of X and Y given Z.

Under the null hypothesis, the statistic $t = r\sqrt{\mathrm{dof}/(1 - r^2)}$ has a Student t distribution with $\mathrm{dof} = n - 2 - |Z|$ degrees of freedom. The p-value is two-sided (Tigramite 5.2, `ParCorr`).

## Pseudo-code

```text
Input:  data X (n x p), indices x, y, set Z
Output: statistic r, p-value

1  r  <- partial correlation of x and y given Z   # from the inverse of the correlation submatrix
2  df <- n - 2 - |Z|
3  t  <- r * sqrt(df / (1 - r^2))
4  p  <- 2 * (1 - F_t(|t|; df))                   # F_t: Student t CDF
5  return r, p
```

## Properties

- The statistic is the same as that of [[FisherZ]]. Only the null distribution is different. For large n the two p-values agree.
- The test finds only linear dependence.
- ParCorr is the default test of [[PCMCI]] for continuous data (Runge et al. 2019).

## Variants

- [[RobustParCorr]]: normal scores first, for non-Gaussian marginals.
- [[ParCorrWLS]]: weighted least squares, for heteroskedastic noise.

## In ETIA-JAX

**Status:** done (increment 2). Code: `etia_jax.ci.ParCorr`.

- **Call.** `etia_jax.ci.ParCorr(X).test(x, y, Z)`. ETIA name: `ParCor`. `test_batch` answers many queries with one `jax.vmap` call.
- **Agreement with ETIA.** The p-values are the same as those of tigramite 5.2 (README, increment 2).

## References

- Runge, J. and contributors. *Tigramite: causal inference and causal discovery for time series* (Python package), version 5.2. [GitHub](https://github.com/jakobrunge/tigramite)
- Runge, J., Nowack, P., Kretschmer, M., Flaxman, S. and Sejdinovic, D. (2019). Detecting and quantifying causal associations in large nonlinear time series datasets. *Science Advances* 5(11): eaau4996. [doi:10.1126/sciadv.aau4996](https://doi.org/10.1126/sciadv.aau4996)

## See also

[[FisherZ]] · [[RobustParCorr]] · [[ParCorrWLS]] · [[PCMCI]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
