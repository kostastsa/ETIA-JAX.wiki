<!-- meta
title: SEM BIC score
kind: score
group: Scores
jax: done (increment 5, `etia_jax.scores.SemBicScore`)
text: draft
-->

<sub>Tags: score · [Scores and score-based search](Family-Score-Based) · Scores · ETIA-JAX: done (increment 5) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

The BIC score of a linear-Gaussian structural equation model.

## Assumptions

- Linear relations and Gaussian noise ([[Structural-Causal-Model]], linear Gaussian form).
- Independent rows.

## Description

The **Bayesian information criterion** (BIC) approximates the log marginal likelihood of a model (Schwarz 1978). It is the maximized log-likelihood minus a penalty for the number of parameters. For a linear Gaussian DAG, the score is a sum of local scores, one for each node X with parents $\mathrm{Pa}$:

$$
\mathrm{score}(X, \mathrm{Pa}) = -n \ln \hat\sigma^2_{X \mid \mathrm{Pa}} - c\, k \ln n.
$$

Here $\hat\sigma^2_{X \mid \mathrm{Pa}}$ is the residual variance of the regression of X on its parents. $k = |\mathrm{Pa}| + 1$ is the number of parameters, and $c$ is the *penalty discount*. With $c = 1$, this is twice the usual BIC (Tetrad convention: higher is better).

## Pseudo-code

```text
Input:  covariance matrix S of the data, sample size n, node x, parent set Pa, penalty c
Output: local score

1  if Pa is empty:  s2 <- S[x, x]
2  else:            s2 <- S[x, x] - S[x, Pa] S[Pa, Pa]^{-1} S[Pa, x]
3  return -n * log(s2) - c * (|Pa| + 1) * log(n)
```

## Properties

- **Decomposable.** The score of a DAG is the sum of the local scores. A search compares two DAGs with the local scores of the nodes whose parents change (Chickering 2002, p. 512).
- **Score equivalent.** Markov equivalent DAGs get the same score.
- **Consistent.** BIC is consistent: in the large sample limit, it prefers the model with the fewest parameters among the models that contain the generating distribution (Chickering 2002, p. 520). Thus [[FGES]] with BIC finds the correct CPDAG in the limit.
- A larger penalty discount gives sparser graphs.

## In ETIA-JAX

**Status:** done (increment 5). Code: `etia_jax.scores.SemBicScore`.

- **Call.** `etia_jax.scores.SemBicScore(X, penalty_discount=1.0).local_score(i, parents)`. A cache keeps each local score. ETIA name: `sem_bic_score` (`ETIA_SETTINGS`).
- **Batches.** Small batches use stacked NumPy solves. Large batches use one JAX call (README, increment 5).
- **Agreement with ETIA.** For random queries, the local scores of ETIA-JAX and of Tetrad 7.6.5 have a relative difference below 2e-12 (README, increment 5).

## References

- Schwarz, G. (1978). Estimating the dimension of a model. *Annals of Statistics* 6(2): 461–464. [doi:10.1214/aos/1176344136](https://doi.org/10.1214/aos/1176344136)
- Chickering, D. M. (2002). Optimal structure identification with greedy search. *Journal of Machine Learning Research* 3: 507–554. [JMLR](https://jmlr.org/papers/v3/chickering02b.html)

## See also

[[FGES]] · [[FisherZ]] · [[BDeu]] · [[Family-Score-Based]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
