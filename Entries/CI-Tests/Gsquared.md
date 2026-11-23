<!-- meta
title: Gsquared
kind: CI test
group: Discrete
jax: done (increment 2, `etia_jax.ci`)
text: draft
-->

<sub>Tags: CI test · [Conditional independence tests](Family-CI-Tests) · Discrete · ETIA-JAX: done (increment 2) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

The G-square test of tigramite.

## Assumptions

- Discrete variables. Tigramite recommends more than 1000 to 2000 rows, because the test is valid only asymptotically.

## Description

The statistic is $G(X; Y \mid Z) = 2n\, \widehat{\mathrm{CMI}}(X; Y \mid Z)$, where $\widehat{\mathrm{CMI}}$ is the plug-in conditional mutual information of the stratified table (Tigramite 5.2, `Gsquared`). This is the same quantity as the statistic of the [[G-Square-Test]]. The null distribution is chi-square, with the degrees of freedom adjusted by the method of Bishop, Fienberg and Holland (1975), as the tigramite documentation states.

## Pseudo-code

```text
Input:  discrete data, indices x, y, set Z
Output: statistic, p-value

1  cmi <- plug-in conditional mutual information of x and y given Z
2  G   <- 2 * n * cmi
3  df  <- sum over strata of (non-empty rows - 1) * (non-empty columns - 1)
4  return G, 1 - F_chi2(G; df)
```

## Properties

- For small samples, tigramite recommends [[CMIsymb]], which uses a permutation test.

## In ETIA-JAX

**Status:** done (increment 2). Code: `etia_jax.ci`.

- **Call.** `etia_jax.ci.Gsquared(X).test(x, y, Z)`. It uses the same tables and the same degrees of freedom as `GSquare`.
- **Agreement with ETIA.** The p-values are the same as those of tigramite 5.2 (README, increment 2).

## References

- Runge, J. and contributors. *Tigramite: causal inference and causal discovery for time series* (Python package), version 5.2. [GitHub](https://github.com/jakobrunge/tigramite)
- Bishop, Y. M. M., Fienberg, S. E. and Holland, P. W. (1975). *Discrete Multivariate Analysis: Theory and Practice*. MIT Press.

## See also

[[G-Square-Test]] · [[CMIsymb]] · [[Chi-Square-Test]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
