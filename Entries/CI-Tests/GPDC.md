<!-- meta
title: GPDC
kind: CI test
group: Nonparametric
jax: done (increment 2, `etia_jax.ci`)
text: draft
-->

<sub>Tags: CI test · [Conditional independence tests](Family-CI-Tests) · Nonparametric · ETIA-JAX: done (increment 2) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

Gaussian process regression on Z, then a distance correlation test of the residuals (tigramite).

## Assumptions

- Additive noise: $X = f(Z) + \varepsilon_X$ and $Y = g(Z) + \varepsilon_Y$ with smooth functions f and g.

## Description

GPDC regresses X and Y on Z with Gaussian process (GP) regression. The kernel is an RBF kernel plus white noise, and the hyperparameters maximize the marginal likelihood. The test then measures the dependence of the two residuals with the **distance correlation** of Székely et al. (2007). Distance correlation is zero if and only if the two residuals are independent (Runge et al. 2019).

Before the distance correlation, the residuals are transformed to uniform marginals. The null distribution of the distance correlation comes from simulation. Tigramite computes it once for each sample size from independent data, and keeps it.

## Pseudo-code

```text
Input:  data, indices x, y, set Z
Output: statistic, p-value

1  r_x <- x - GP regression of x on Z      # RBF + white noise kernel, ML-II hyperparameters
2  r_y <- y - GP regression of y on Z
3  u_x, u_y <- empirical CDF transforms of r_x, r_y
4  d <- distance correlation of u_x and u_y
5  p <- fraction of the simulated null values for this n that are >= d
6  return d, p
```

## Properties

- The test finds nonlinear dependence under additive noise. It is less general than [[CMIknn]] but needs fewer samples (Runge et al. 2019).
- GP regression costs $O(n^3)$ for each query.
- The p-value comes from a simulated null distribution. Thus two runs can give different decisions near alpha.

## In ETIA-JAX

**Status:** done (increment 2). Code: `etia_jax.ci`.

- **Call.** `etia_jax.ci.GPDC(X).test(x, y, Z)`.
- **Agreement with ETIA.** The decisions are the same as those of tigramite 5.2. The p-values differ, because the null distributions are random (README, increment 2).

## References

- Runge, J., Nowack, P., Kretschmer, M., Flaxman, S. and Sejdinovic, D. (2019). Detecting and quantifying causal associations in large nonlinear time series datasets. *Science Advances* 5(11): eaau4996. [doi:10.1126/sciadv.aau4996](https://doi.org/10.1126/sciadv.aau4996)
- Székely, G. J., Rizzo, M. L. and Bakirov, N. K. (2007). Measuring and testing dependence by correlation of distances. *Annals of Statistics* 35(6): 2769–2794. [doi:10.1214/009053607000000505](https://doi.org/10.1214/009053607000000505)
- Runge, J. and contributors. *Tigramite: causal inference and causal discovery for time series* (Python package), version 5.2. [GitHub](https://github.com/jakobrunge/tigramite)

## See also

[[CMIknn]] · [[KCI]] · [[CCI]] · [[PCMCI]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
