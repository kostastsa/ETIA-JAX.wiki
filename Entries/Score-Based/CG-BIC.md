<!-- meta
title: Conditional Gaussian score
kind: score
group: Scores
jax: done (increment 5, `etia_jax.scores.ConditionalGaussianScore`)
text: draft
-->

<sub>Tags: score · [Scores and score-based search](Family-Score-Based) · Scores · ETIA-JAX: done (increment 5) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

The BIC score of the conditional Gaussian model for mixed data.

## Assumptions

- The conditional Gaussian model: given the discrete variables, the continuous variables are jointly Gaussian. The discrete variables are multinomial (Andrews et al. 2018).

## Description

The **CG score** is a BIC score for mixed data (Andrews et al. 2018). For a node X with parents Pa, it splits the data by the configurations of the discrete variables among $\{X\} \cup \mathrm{Pa}$:

- for a continuous X: in each cell, a Gaussian regression of X on the continuous parents,
- for a discrete X: the ratio of two CG likelihoods, with and without X, gives the conditional likelihood of X.

The local score is $2\ell - c\, k \ln n$, with the maximized log-likelihood $\ell$, the number of parameters $k$ and the penalty discount $c$. The [[CG-LRT]] test uses the same likelihood.

## Pseudo-code

```text
Input:  mixed data, node x, parents Pa, penalty c
Output: local score

1  D <- discrete variables in {x} + Pa;  C <- continuous variables in {x} + Pa
2  l(A) <- sum over the cells of D restricted to A of (count term + Gaussian log-likelihood of C in the cell)
3  lik <- l({x} + Pa) - l(Pa)                      # conditional log-likelihood of x
4  k   <- parameters({x} + Pa) - parameters(Pa)
5  return 2 * lik - c * k * log(n)
```

## Properties

- The score is decomposable. Andrews et al. report that it scales to large mixed data sets (Andrews et al. 2018).
- With many discrete parents, the cells become small, and the Gaussian fits become unstable.

## In ETIA-JAX

**Status:** done (increment 5). Code: `etia_jax.scores.ConditionalGaussianScore`.

- **Call.** `etia_jax.scores.ConditionalGaussianScore(X, kinds, penalty_discount=1.0)`. ETIA name: `cg_bic`. The score uses the vmapped kernel of the CG-LRT test.
- **Agreement with ETIA.** Relative difference below 2e-12 with Tetrad 7.6.5 (README, increment 5).

## References

- Andrews, B., Ramsey, J. and Cooper, G. F. (2018). Scoring Bayesian networks of mixed variables. *International Journal of Data Science and Analytics* 6(1): 3–18. [doi:10.1007/s41060-017-0085-7](https://doi.org/10.1007/s41060-017-0085-7)
- Andrews, B., Ramsey, J. and Cooper, G. F. (2019). Learning high-dimensional directed acyclic graphs with mixed data-types. In *Proceedings of the 2019 ACM SIGKDD Workshop on Causal Discovery*, PMLR 104: 4–21. [PMLR](https://proceedings.mlr.press/v104/andrews19a.html)

**Not verified.** Andrews et al. (2018) is not in the corpus. The description follows Andrews et al. (2019), Section 2, which summarizes the CG score, and the ETIA-JAX code.

## See also

[[CG-LRT]] · [[DG-BIC]] · [[FGES]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
