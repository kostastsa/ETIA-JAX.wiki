<!-- meta
title: Chi-square test
kind: CI test
group: Discrete
jax: done (increment 2, `etia_jax.ci`)
text: draft
-->

<sub>Tags: CI test · [Conditional independence tests](Family-CI-Tests) · Discrete · ETIA-JAX: done (increment 2) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

A test of conditional independence of discrete variables with the Pearson chi-square statistic in each stratum of Z.

## Assumptions

- Discrete (categorical) variables.
- Enough rows in each cell of the contingency table. The chi-square approximation is poor for sparse tables.

## Description

For each value z of the conditioning set Z (a *stratum*), the test makes the contingency table of X and Y. Under $X \perp Y \mid Z$, the expected count of cell $(a, b)$ in stratum z is $E_{abz} = N_{a+z} N_{+bz} / N_{++z}$. The statistic sums over all cells:

$$
X^2 = \sum_{z} \sum_{a, b} \frac{(N_{abz} - E_{abz})^2}{E_{abz}}.
$$

Under the null hypothesis, $X^2$ has approximately a chi-square distribution. The degrees of freedom are a sum over the strata. In each stratum, they are (number of rows with a non-zero margin − 1) × (number of columns with a non-zero margin − 1). This rule removes empty rows and columns, as Spirtes et al. recommend for zero entries (Spirtes et al. 2000, p. 95).

## Pseudo-code

```text
Input:  discrete data, indices x, y, set Z
Output: statistic, p-value

1  stat <- 0;  df <- 0
2  for each stratum z of Z with N_z > 0:
3      T <- table of x and y in the rows with Z = z
4      E <- outer(row sums, column sums) / N_z
5      stat <- stat + sum over cells with E > 0 of (T - E)^2 / E
6      df <- df + (rows with sum > 0 - 1) * (columns with sum > 0 - 1)
7  return stat, 1 - F_chi2(stat; df)
```

## Properties

- The number of strata grows exponentially with |Z|. Thus the test needs many rows for large conditioning sets.
- For large n, the chi-square test and the [[G-Square-Test]] give almost the same p-values.

## In ETIA-JAX

**Status:** done (increment 2). Code: `etia_jax.ci`.

- **Call.** `etia_jax.ci.ChiSquare(X).test(x, y, Z)`. ETIA name: `chisquare`. The tables of many queries are made in one batch (`jax.vmap`).
- **Agreement with ETIA.** The p-values are the same as those of Tetrad 7.6.5 `IndTestChiSquare` (difference below 1e-6) (README, increment 2).
- **Tetrad and threads.** Tetrad 7.6.5 uses this test from parallel threads in FCI and GFCI, and the test is not safe for this. Thus some Tetrad searches stop with an error (README, increment 4).

## References

- Spirtes, P., Glymour, C. and Scheines, R. (2000). *Causation, Prediction, and Search*, 2nd edition. MIT Press.
- Bishop, Y. M. M., Fienberg, S. E. and Holland, P. W. (1975). *Discrete Multivariate Analysis: Theory and Practice*. MIT Press.

## See also

[[G-Square-Test]] · [[Gsquared]] · [[CMIsymb]] · [[Family-CI-Tests]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
