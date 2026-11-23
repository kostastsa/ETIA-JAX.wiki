<!-- meta
title: RegressionCI
kind: CI test
group: Mixed
jax: done (increment 2, `etia_jax.ci`)
text: draft
-->

<sub>Tags: CI test · [Conditional independence tests](Family-CI-Tests) · Mixed · ETIA-JAX: done (increment 2) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

A test that compares regression models with and without X for mixed data (tigramite).

## Assumptions

- A continuous target follows a linear Gaussian regression. A discrete target follows a multinomial logistic regression.

## Description

To test $X \perp Y \mid Z$, RegressionCI compares two regressions of one of the variables, for example Y given $\{X\} \cup Z$ against Y given Z. The criterion is the **deviance** of the two fits. Under the null hypothesis, the deviance difference has asymptotically a chi-square distribution. The degrees of freedom are the difference of the numbers of parameters (Tigramite 5.2, `RegressionCI`).

The model of the regression depends on the type of the target:

- continuous target: linear regression,
- discrete target: multinomial logistic regression.

The test chooses which variable is the target by fixed rules on the types of X and Y. Tigramite states that the test is asymptotically equivalent to the mixed-data tests of Tsagris et al. (2018). Tsagris et al. use an F statistic for linear regression, and RegressionCI uses a likelihood-ratio statistic.

## Pseudo-code

```text
Input:  mixed data, indices x, y, set Z, variable types
Output: statistic, p-value

1  (target, other) <- choose (y, x) or (x, y) from the types
2  d_full    <- deviance of the regression of target on {other} + Z
3  d_reduced <- deviance of the regression of target on Z
4  stat <- d_reduced - d_full;  df <- parameters(full) - parameters(reduced)
5  return stat, 1 - F_chi2(stat; df)
```

## Properties

- The test works for all combinations of continuous and discrete X, Y and Z.
- It finds only dependence that the regression models can express (linear in the logits or in the mean).

## In ETIA-JAX

**Status:** done (increment 2). Code: `etia_jax.ci`.

- **Call.** `etia_jax.ci.RegressionCI(X, kinds).test(x, y, Z)`. The multinomial logistic regression uses the sklearn default L2 penalty C = 1, as tigramite does.
- **Agreement with ETIA.** The statistic is within 1e-3 of tigramite 5.2. The difference comes from the stop tolerance 1e-4 of sklearn (README, increment 2).

## References

- Runge, J. and contributors. *Tigramite: causal inference and causal discovery for time series* (Python package), version 5.2. [GitHub](https://github.com/jakobrunge/tigramite)
- Tsagris, M., Borboudakis, G., Lagani, V. and Tsamardinos, I. (2018). Constraint-based causal discovery with mixed data. *International Journal of Data Science and Analytics* 6(1): 19–30. [doi:10.1007/s41060-018-0097-y](https://doi.org/10.1007/s41060-018-0097-y)

**Not verified.** Tsagris et al. (2018) is not in the corpus, because no open copy was available to the download script. The comparison with their tests follows the tigramite documentation.

## See also

[[CG-LRT]] · [[DG-LRT]] · [[ParCorr]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
