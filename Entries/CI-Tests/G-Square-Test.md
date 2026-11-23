<!-- meta
title: G-square test
kind: CI test
group: Discrete
jax: done (increment 2, `etia_jax.ci`)
text: draft
-->

<sub>Tags: CI test · [Conditional independence tests](Family-CI-Tests) · Discrete · ETIA-JAX: done (increment 2) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

A likelihood-ratio test of conditional independence of discrete variables (Tetrad).

## Assumptions

- Discrete variables, and enough rows in each cell of the contingency table.

## Description

The test uses the same stratified contingency tables as the [[Chi-Square-Test]]. The statistic is the likelihood-ratio statistic

$$
G^2 = 2 \sum_{z} \sum_{a, b} N_{abz} \ln \frac{N_{abz} N_{++z}}{N_{a+z} N_{+bz}}.
$$

Under $X \perp Y \mid Z$, $G^2$ has asymptotically a chi-square distribution. The degrees of freedom use the same rule as the chi-square test: in each stratum, (non-empty rows − 1) × (non-empty columns − 1) (Spirtes et al. 2000, p. 95). $G^2$ is also $2n$ times the plug-in estimate of the conditional mutual information $I(X; Y \mid Z)$.

## Pseudo-code

```text
Input:  discrete data, indices x, y, set Z
Output: statistic, p-value

1  stat <- 0;  df <- 0
2  for each stratum z of Z with N_z > 0:
3      T <- table of x and y in the rows with Z = z
4      E <- outer(row sums, column sums) / N_z
5      stat <- stat + 2 * sum over cells with T > 0 of T * log(T / E)
6      df <- df + (rows with sum > 0 - 1) * (columns with sum > 0 - 1)
7  return stat, 1 - F_chi2(stat; df)
```

## Properties

- The G² test is the standard discrete test of PC and of [[MMHC]]. Tsamardinos et al. discuss the degrees of freedom and other corrections for sparse tables (Tsamardinos et al. 2006, p. 42).
- The test needs many rows when |Z| is large, because the number of strata grows exponentially.

## In ETIA-JAX

**Status:** done (increment 2). Code: `etia_jax.ci`.

- **Call.** `etia_jax.ci.GSquare(X).test(x, y, Z)`. ETIA name: `gsquare`. Batched with `jax.vmap`.
- **Agreement with ETIA.** The p-values are the same as those of Tetrad 7.6.5 `IndTestGSquare` (difference below 1e-6) (README, increment 2).

## References

- Spirtes, P., Glymour, C. and Scheines, R. (2000). *Causation, Prediction, and Search*, 2nd edition. MIT Press.
- Tsamardinos, I., Brown, L. E. and Aliferis, C. F. (2006). The max-min hill-climbing Bayesian network structure learning algorithm. *Machine Learning* 65(1): 31–78. [doi:10.1007/s10994-006-6889-7](https://doi.org/10.1007/s10994-006-6889-7)

## See also

[[Chi-Square-Test]] · [[Gsquared]] · [[CMIsymb]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
