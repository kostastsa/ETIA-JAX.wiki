<!-- meta
title: Degenerate Gaussian score
kind: score
group: Scores
jax: done (increment 5, `etia_jax.scores.DegenerateGaussianScore`)
text: draft
-->

<sub>Tags: score · [Scores and score-based search](Family-Score-Based) · Scores · ETIA-JAX: done (increment 5) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

The BIC score of the degenerate Gaussian embedding of mixed data.

## Assumptions

- After the embedding of the discrete variables as indicators, the variables are treated as jointly Gaussian.

## Description

The **DG score** embeds each discrete variable as its one-hot indicators without the last indicator. Then it treats all columns as jointly Gaussian and uses a Gaussian BIC score on the embedded columns of each node (Andrews et al. 2019, Section 3). For a node X with embedded columns $E_X$ and parents with embedded columns $E_{\mathrm{Pa}}$:

$$
\mathrm{score}(X, \mathrm{Pa}) = -n \ln \frac{\det \hat\Sigma_{E_X \cup E_{\mathrm{Pa}}}}{\det \hat\Sigma_{E_{\mathrm{Pa}}}} - c\, k \ln n,
$$

with $k$ the number of parameters of the regression of $E_X$ on $E_{\mathrm{Pa}}$.

**Embedding values.** An affine change of the embedded values of a discrete variable does not change the order of the DG scores (Andrews et al. 2019, Lemma 1, p. 9).

## Pseudo-code

```text
Input:  embedded covariance S, sample size n, embedded columns Ex of x and Ep of Pa, penalty c
Output: local score

1  ld_full <- log det S[Ex + Ep, Ex + Ep]
2  ld_pa   <- log det S[Ep, Ep]   (0 if Pa is empty)
3  k <- |Ex| * (|Ep| + 1)
4  return -n * (ld_full - ld_pa) - c * k * log(n)
```

## Properties

- The score needs only the covariance matrix of the embedded data. Thus it is fast, also for many variables.
- Andrews et al. report good accuracy in high-dimensional mixed settings (Andrews et al. 2019).

## In ETIA-JAX

**Status:** done (increment 5). Code: `etia_jax.scores.DegenerateGaussianScore`.

- **Call.** `etia_jax.scores.DegenerateGaussianScore(X, kinds, penalty_discount=1.0)`. ETIA name: `dg_bic`.
- **Agreement with ETIA.** Relative difference below 2e-12 with Tetrad 7.6.5 (README, increment 5).

## References

- Andrews, B., Ramsey, J. and Cooper, G. F. (2019). Learning high-dimensional directed acyclic graphs with mixed data-types. In *Proceedings of the 2019 ACM SIGKDD Workshop on Causal Discovery*, PMLR 104: 4–21. [PMLR](https://proceedings.mlr.press/v104/andrews19a.html)

## See also

[[DG-LRT]] · [[CG-BIC]] · [[SEM-BIC]] · [[FGES]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
