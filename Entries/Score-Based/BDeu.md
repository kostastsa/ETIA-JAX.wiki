<!-- meta
title: BDeu score
kind: score
group: Scores
jax: done (increment 5, `etia_jax.scores.BdeuScore`)
text: draft
-->

<sub>Tags: score · [Scores and score-based search](Family-Score-Based) · Scores · ETIA-JAX: done (increment 5) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

The Bayesian Dirichlet equivalent uniform score for discrete data.

## Assumptions

- Discrete variables with multinomial distributions given their parents.
- Dirichlet priors on the parameters, with parameter independence and modularity.

## Description

The **BDe** metric is the marginal likelihood of a discrete Bayesian network with Dirichlet priors. A prior network and an *equivalent sample size* $N'$ give the hyperparameters (Heckerman et al. 1994). When the prior network is uniform, each hyperparameter is $N'_{ijk} = N' / (r_i q_i)$. Here $r_i$ is the number of values of node i and $q_i$ the number of configurations of its parents. This special case is **BDeu** (Heckerman et al. 1994, p. 7 of the arXiv version).

The local score of node i is

$$
\sum_{j=1}^{q_i} \Bigl[\ln \frac{\Gamma(N'_{ij})}{\Gamma(N'_{ij} + N_{ij})} + \sum_{k=1}^{r_i} \ln \frac{\Gamma(N'_{ijk} + N_{ijk})}{\Gamma(N'_{ijk})}\Bigr],
$$

with the counts $N_{ijk}$ of the data and $N'_{ij} = \sum_k N'_{ijk}$, plus the log of a structure prior.

## Pseudo-code

```text
Input:  counts N[j, k] of node i (parent configuration j, value k), ess, structure prior term
Output: local score

1  a_cell <- ess / (q * r);  a_row <- ess / q
2  s <- 0
3  for each parent configuration j:
4      s <- s + lgamma(a_row) - lgamma(a_row + sum_k N[j, k])
5      for each value k:  s <- s + lgamma(a_cell + N[j, k]) - lgamma(a_cell)
6  return s + log structure prior(|Pa|)
```

## Properties

- **Score equivalent.** BDe gives the same score to equivalent DAGs (likelihood equivalence) (Heckerman et al. 1994).
- **Decomposable.** The score is a sum over nodes.
- The equivalent sample size controls the sparsity. A small value gives sparser graphs.

## In ETIA-JAX

**Status:** done (increment 5). Code: `etia_jax.scores.BdeuScore`.

- **Call.** `etia_jax.scores.BdeuScore(X, sample_prior=1.0, structure_prior=...)`. ETIA name: `bdeu`, with `structure_prior=1.0`.
- **Agreement with ETIA.** The local scores agree with Tetrad 7.6.5 to a relative difference below 2e-12 (README, increment 5).
- **Tetrad defect (kept only in `tetrad_compat` mode).** The structure prior of Tetrad uses N − 1, where N is the number of rows. It must use the number of other variables (README, increment 5).

## References

- Heckerman, D., Geiger, D. and Chickering, D. M. (1994). Learning Bayesian networks: the combination of knowledge and statistical data. In *Proceedings of the 10th Conference on Uncertainty in Artificial Intelligence (UAI)*, 293–301. Journal version: *Machine Learning* 20 (1995): 197–243. [arXiv:1302.6815](https://arxiv.org/abs/1302.6815)
- Chickering, D. M. (2002). Optimal structure identification with greedy search. *Journal of Machine Learning Research* 3: 507–554. [JMLR](https://jmlr.org/papers/v3/chickering02b.html)

**Not verified.** The page numbers 293–301 of the UAI version come from memory of the arXiv record, not from the PDF.

## See also

[[Discrete-BIC]] · [[SEM-BIC]] · [[FGES]] · [[G-Square-Test]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
