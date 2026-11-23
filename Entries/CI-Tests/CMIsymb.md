<!-- meta
title: CMIsymb
kind: CI test
group: Discrete
jax: done (increment 2, `etia_jax.ci`)
text: draft
-->

<sub>Tags: CI test · [Conditional independence tests](Family-CI-Tests) · Discrete · ETIA-JAX: done (increment 2) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

A test of zero conditional mutual information of symbolic (discrete) variables, with a permutation null (tigramite).

## Assumptions

- Discrete (symbolic) variables.
- For the permutation null: exchangeability of X within groups of rows with the same value of Z.

## Description

The statistic is the plug-in estimate of the conditional mutual information

$$
I(X; Y \mid Z) = \sum_z p(z) \sum_{x, y} p(x, y \mid z) \log \frac{p(x, y \mid z)}{p(x \mid z)\, p(y \mid z)}
$$

from the counts of the stratified table (Tigramite 5.2, `CMIsymb`). The test makes the null distribution with a *local shuffle*: it permutes the values of X only among rows with the same value of Z. This keeps the dependence of X on Z and breaks the dependence on Y given Z. The p-value is the fraction of shuffled statistics that are at least as large as the observed statistic.

## Pseudo-code

```text
Input:  discrete data, indices x, y, set Z, number of shuffles B
Output: statistic, p-value

1  I0 <- plug-in CMI of x and y given Z
2  for b in 1..B:
3      x_b <- x permuted within each stratum of Z
4      I_b <- plug-in CMI of x_b and y given Z
5  return I0, (1 + #{b : I_b >= I0}) / (1 + B)
```

## Properties

- The permutation null does not need a large-sample approximation. Thus the test is more reliable than [[Gsquared]] for small samples.
- The p-value is random. Two runs can give different decisions near alpha.

## In ETIA-JAX

**Status:** done (increment 2). Code: `etia_jax.ci`.

- **Call.** `etia_jax.ci.CMIsymb(X).test(x, y, Z)`.
- **Agreement with ETIA.** The decisions are the same as those of tigramite 5.2. The p-values differ, because the null distributions are random (README, increment 2).
- **Tigramite defect.** In tigramite 5.2, CMIsymb stops with a numba error when the conditioning set is not empty. In ETIA, this stops the search (README, increment 6).

## References

- Runge, J. and contributors. *Tigramite: causal inference and causal discovery for time series* (Python package), version 5.2. [GitHub](https://github.com/jakobrunge/tigramite)
- Runge, J. (2018). Conditional independence testing based on a nearest-neighbor estimator of conditional mutual information. In *Proceedings of the 21st International Conference on Artificial Intelligence and Statistics (AISTATS)*, PMLR 84: 938–947. [PMLR](https://proceedings.mlr.press/v84/runge18a.html)

## See also

[[Gsquared]] · [[CMIknn]] · [[G-Square-Test]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
