<!-- meta
title: FGES
kind: algorithm
group: Searches
jax: done (increment 5, `etia_jax.search.fges.fges`)
text: draft
-->

<sub>Tags: algorithm · [Scores and score-based search](Family-Score-Based) · Searches · ETIA-JAX: done (increment 5) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

Fast greedy equivalence search: add edges, then remove edges, in the space of CPDAGs.

## Assumptions

- [[Causal-Sufficiency]], and a distribution that is faithful to a DAG.
- A decomposable, score-equivalent and consistent score, for example [[SEM-BIC]] or [[BDeu]].

## Description

**GES** (Chickering 2002) searches over Markov equivalence classes, each represented by its [[CPDAG]]. It has two phases:

1. **Forward phase.** Start from the empty graph. At each step, apply the operator `Insert(X, Y, T)` with the largest increase of the score. The operator adds the edge X → Y and orients some undirected edges T into Y (Chickering 2002, Definition 12, p. 527). Stop when no insertion increases the score.
2. **Backward phase.** At each step, apply the operator `Delete(X, Y, H)` with the largest increase of the score (Chickering 2002, Definition 13, p. 527). Stop when no deletion increases the score.

After each operator, the graph is completed again to a CPDAG.

**FGES** (Ramsey et al. 2017) is a fast implementation of GES. It caches the score differences of the operators, and it recomputes only the operators near the last change. It also computes the scores in parallel. Ramsey et al. report searches with a million variables on sparse graphs.

## Pseudo-code

```text
Input:  score S, variables V
Output: CPDAG

1  G <- empty graph
2  repeat                                              # forward phase
3      (X, Y, T) <- the valid Insert with the largest score increase d
4      if d <= 0: break
5      apply Insert(X, Y, T);  G <- CPDAG of the result (Meek rules)
6  repeat                                              # backward phase
7      (X, Y, H) <- the valid Delete with the largest score increase d
8      if d <= 0: break
9      apply Delete(X, Y, H);  G <- CPDAG of the result
10 return G
```

## Properties

- **Large sample optimality.** With a consistent score, GES finds the CPDAG of the generating DAG in the large sample limit (Chickering 2002, Lemmas 9 and 10, p. 523).
- **Local consistency is the key property.** An added edge that removes a false independence increases the score. A deleted edge that is not necessary also increases it (Chickering 2002, Lemma 7, p. 520).
- **No CI tests.** The search uses only score differences. Thus it does not need separating sets.

## In ETIA-JAX

**Status:** done (increment 5). Code: `etia_jax.search.fges.fges`.

- **Call.** `etia_jax.search.fges.fges(score)` returns a CPDAG.
- **Two modes.** The default uses the three rounds of forward and backward steps of Tetrad, with index orders and no degree limit. With `tetrad_compat=True`, a Python copy of Tetrad 7.6.5 `Fges`, `Bes` and `MeekRules` runs on the Tetrad graph emulation `TGraph` (README, increment 5).
- **Agreement with ETIA.** FGES gives the same CPDAG as ETIA in all 69 fixture searches.
- **Speed.** FGES of ETIA-JAX is 3 to 6 times slower than Tetrad on continuous data, because the search runs in Python (README, increment 5).
- **Tetrad defect (kept only in `tetrad_compat` mode).** FGES takes the degree limit of the score: ceil(ln n) for most scores, 1000 for the discrete BIC score.

## References

- Chickering, D. M. (2002). Optimal structure identification with greedy search. *Journal of Machine Learning Research* 3: 507–554. [JMLR](https://jmlr.org/papers/v3/chickering02b.html)
- Ramsey, J., Glymour, M., Sanchez-Romero, R. and Glymour, C. (2017). A million variables and more: the Fast Greedy Equivalence Search algorithm for learning high-dimensional graphical causal models, with an application to functional magnetic resonance images. *International Journal of Data Science and Analytics* 3(2): 121–129. [doi:10.1007/s41060-016-0032-z](https://doi.org/10.1007/s41060-016-0032-z)
- Meek, C. (1995). Causal inference and causal explanation with background knowledge. In *Proceedings of the 11th Conference on Uncertainty in Artificial Intelligence (UAI)*, 403–410. [arXiv:1302.4972](https://arxiv.org/abs/1302.4972)

**Not verified.** Ramsey et al. (2017) is not in the corpus. The description of the FGES speed-ups follows the abstract and the ETIA-JAX code.

## See also

[[SEM-BIC]] · [[BDeu]] · [[GFCI]] · [[GRaSP]] · [[BOSS]] · [[CPDAG]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
