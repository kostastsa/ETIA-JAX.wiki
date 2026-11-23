<!-- meta
title: FBED
kind: algorithm
jax: planned (increment 8)
text: draft
-->

<sub>Tags: algorithm · [Feature selection](Family-Feature-Selection) · ETIA-JAX: planned (increment 8) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

Forward-backward selection with early dropping.

## Assumptions

- For the guarantees: a distribution faithful to a Bayesian network (or a MAG), and perfect CI tests (Borboudakis and Tsamardinos 2019).

## Description

**Forward-backward selection** (FBS) adds, at each step, the variable that is most strongly dependent on the target given the selected set. It stops when no variable is dependent. Then a backward phase removes variables that are independent of the target given the others.

**Early dropping.** FBED adds one heuristic to the forward phase. After each step, it **drops** each remaining candidate that is independent of the target given the selected set. The dropped variables do not take part in the next steps of this run. Thus the number of tests decreases strongly (Borboudakis and Tsamardinos 2019, Section 3.1).

**Runs.** One run ends when no candidate remains. FBED$^K$ starts K more runs with all variables that are not selected (Borboudakis and Tsamardinos 2019, Algorithm 2):

- FBED$^0$ performs the first run only,
- FBED$^1$ performs one more run,
- FBED$^\infty$ performs runs until no variable is added.

## Pseudo-code

```text
Input:  data, target T, CI test ci, alpha, K
Output: selected set S

1  S <- empty
2  for run = 0 .. K (or until no change):
3      R <- all variables not in S
4      while R is not empty:
5          drop each X in R with ci(T, X, S) showing independence
6          if R is empty: break
7          X* <- the variable in R with the strongest dependence on T given S
8          S <- S + {X*};  R <- R - {X*}
9  backward: remove each X in S with ci(T, X, S - {X}) showing independence
10 return S
```

## Properties

- **Guarantees.** FBED$^0$ returns a superset of the adjacent nodes of T. FBED$^1$ returns the Markov blanket, if the distribution is faithful to a Bayesian network. FBED$^\infty$ returns the Markov blanket, if the distribution is faithful to a MAG (Borboudakis and Tsamardinos 2019, Section 1).
- **Accuracy.** FBED$^K$ performs equally well to feature selection with LASSO in the experiments of the paper (Borboudakis and Tsamardinos 2019, Section 1).
- FBED is one of the two feature selection algorithms of the AFS module of ETIA (Biza et al. 2025, p. 69).

## In ETIA-JAX

**Status:** planned (increment 8).

- **Plan.** Increment 8 ports AFS with FBED and SES ([[Predictive-Models]]). ETIA calls the R code `fbed_with_idx.R` (package MXM). ETIA-JAX plans a JAX version with the CI tests of increment 2.

## References

- Borboudakis, G. and Tsamardinos, I. (2019). Forward-backward selection with early dropping. *Journal of Machine Learning Research* 20(8): 1–39. [arXiv:1705.10770](https://arxiv.org/abs/1705.10770)
- Biza, K., Ntroumpogiannis, A., Triantafillou, S. and Tsamardinos, I. (2025). ETIA: Towards an automated causal discovery pipeline. In *Discovery Science (DS 2024)*, LNAI 15244, 65–80. Springer. [doi:10.1007/978-3-031-78980-9_5](https://doi.org/10.1007/978-3-031-78980-9_5)

**Not verified.** The corpus has the arXiv version (2017). The journal data (JMLR 20(8), 2019) come from memory.

## See also

[[Markov-Blanket]] · [[SES]] · [[IAMB]] · [[Family-Feature-Selection]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
