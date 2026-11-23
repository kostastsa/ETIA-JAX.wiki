<!-- meta
title: Conditional Gaussian LRT
kind: CI test
group: Mixed
jax: done (increment 2, `etia_jax.ci`)
text: draft
-->

<sub>Tags: CI test · [Conditional independence tests](Family-CI-Tests) · Mixed · ETIA-JAX: done (increment 2) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

A likelihood-ratio test for mixed data under the conditional Gaussian model (Tetrad).

## Assumptions

- The **conditional Gaussian** (CG) model: given the discrete variables, the continuous variables are jointly Gaussian, and the discrete variables follow a multinomial distribution (Andrews et al. 2018).
- Enough rows in each cell of the discrete variables, because the model fits one Gaussian per cell.

## Description

To test $X \perp Y \mid Z$, the test compares two conditional Gaussian models of X:

- the full model, X given $\{Y\} \cup Z$,
- the reduced model, X given Z.

The statistic is twice the difference of the maximized log-likelihoods, $\Lambda = 2(\ell_{\text{full}} - \ell_{\text{reduced}})$. Under the null hypothesis, $\Lambda$ has asymptotically a chi-square distribution. The degrees of freedom are the difference of the numbers of parameters of the two models.

The likelihood of a CG model splits by the cells of the discrete parents. In each cell, the continuous part is a Gaussian regression, and the discrete part is a table of counts. Andrews et al. use the same likelihood in the [[CG-BIC]] score (Andrews et al. 2018).

## Pseudo-code

```text
Input:  mixed data, indices x, y, set Z
Output: statistic, p-value

1  l_full    <- max log-likelihood of x given {y} + Z under the CG model
2  l_reduced <- max log-likelihood of x given Z under the CG model
3  stat <- 2 * (l_full - l_reduced)
4  df   <- parameters(full) - parameters(reduced)
5  return stat, 1 - F_chi2(stat; df)
```

## Properties

- The test is not symmetric: X given (Y, Z) and Y given (X, Z) can give different p-values. Tetrad keeps one cache entry for each direction (README, increment 3).
- With many discrete parents, the cells become small and the test loses power.

## In ETIA-JAX

**Status:** done (increment 2). Code: `etia_jax.ci`.

- **Call.** `etia_jax.ci.CGLrt(X, kinds).test(x, y, Z)`. ETIA name: `cg_lrt`. The kernel of the test is vmapped, and the [[CG-BIC]] score uses the same kernel.
- **Agreement with ETIA.** The p-values are the same as those of Tetrad 7.6.5 `IndTestConditionalGaussianLrt` (difference below 1e-6) (README, increment 2).

## References

- Andrews, B., Ramsey, J. and Cooper, G. F. (2018). Scoring Bayesian networks of mixed variables. *International Journal of Data Science and Analytics* 6(1): 3–18. [doi:10.1007/s41060-017-0085-7](https://doi.org/10.1007/s41060-017-0085-7)
- Andrews, B., Ramsey, J. and Cooper, G. F. (2019). Learning high-dimensional directed acyclic graphs with mixed data-types. In *Proceedings of the 2019 ACM SIGKDD Workshop on Causal Discovery*, PMLR 104: 4–21. [PMLR](https://proceedings.mlr.press/v104/andrews19a.html)

**Not verified.** Andrews et al. (2018) is not in the corpus, because no open copy was available to the download script. The description of the CG model follows Andrews et al. (2019), which summarizes it, and the ETIA-JAX code.

## See also

[[DG-LRT]] · [[CG-BIC]] · [[RegressionCI]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
