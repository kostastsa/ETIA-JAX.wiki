<!-- meta
title: Discrete BIC score
kind: score
group: Scores
jax: done (increment 5, `etia_jax.scores.DiscreteBicScore`)
text: draft
-->

<sub>Tags: score · [Scores and score-based search](Family-Score-Based) · Scores · ETIA-JAX: done (increment 5) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

The BIC score of a multinomial model for discrete data.

## Assumptions

- Discrete variables with multinomial distributions given their parents.

## Description

For a node X with $r$ values and parents with $q$ configurations, the maximized log-likelihood is $\ell = \sum_{j,k} N_{jk} \ln (N_{jk} / N_j)$. The local score is

$$
\mathrm{score}(X, \mathrm{Pa}) = 2\ell - c\, q (r - 1) \ln n + 2 \ln \pi(\mathrm{Pa}),
$$

with the penalty discount $c$ and a structure prior $\pi$ on the number of parents (Tetrad convention: higher is better). The BIC penalty comes from Schwarz (1978).

## Pseudo-code

```text
Input:  counts N[j, k] of node x, sample size n, penalty c, structure prior
Output: local score

1  lik <- sum over cells with N[j, k] > 0 of N[j, k] * log(N[j, k] / N[j])
2  params <- q * (r - 1)
3  return 2 * lik - c * params * log(n) + 2 * log prior(|Pa|)
```

## Properties

- Decomposable and score equivalent, as BIC is in general.
- Consistent in the large sample limit (Chickering 2002, p. 520).
- The number of parameters grows exponentially with the number of parents. Thus the score strongly penalizes large parent sets.

## In ETIA-JAX

**Status:** done (increment 5). Code: `etia_jax.scores.DiscreteBicScore`.

- **Call.** `etia_jax.scores.DiscreteBicScore(X, penalty_discount=1.0, structure_prior=1.0)`. ETIA name: `discrete_bic`.
- **Agreement with ETIA.** Relative difference below 2e-12 with Tetrad 7.6.5 (README, increment 5).
- **Tetrad defects (kept only in `tetrad_compat` mode).** The structure prior term has the wrong sign, so more parents give a higher score. FGES takes a degree limit of 1000 from this score (README, increment 5).

## References

- Schwarz, G. (1978). Estimating the dimension of a model. *Annals of Statistics* 6(2): 461–464. [doi:10.1214/aos/1176344136](https://doi.org/10.1214/aos/1176344136)
- Chickering, D. M. (2002). Optimal structure identification with greedy search. *Journal of Machine Learning Research* 3: 507–554. [JMLR](https://jmlr.org/papers/v3/chickering02b.html)

## See also

[[BDeu]] · [[SEM-BIC]] · [[FGES]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
