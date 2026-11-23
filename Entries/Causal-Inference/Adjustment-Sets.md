<!-- meta
title: Adjustment sets
kind: procedure
jax: planned (increment 10)
text: draft
-->

<sub>Tags: procedure · [Causal inference](Family-Causal-Inference) · ETIA-JAX: planned (increment 10) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

Sets of covariates that give an unbiased estimate of a causal effect by adjustment (back-door and generalized criteria).

## Description

A set Z is an **adjustment set** for the effect of X on Y if

$$
P(y \mid \mathrm{do}(x)) = \sum_z P(y \mid x, z)\, P(z).
$$

Then the causal effect follows from observational data by the adjustment formula.

**Back-door criterion (DAG).** Z satisfies the back-door criterion relative to (X, Y) in a DAG if (Pearl 2009, Definition 3.3.1, p. 79):

1. no node in Z is a descendant of X, and
2. Z blocks every path between X and Y that contains an arrow into X.

A set that satisfies the back-door criterion is an adjustment set (Pearl 2009, Theorem 3.3.2, p. 79).

**Generalized adjustment criterion (DAG, CPDAG, MAG, PAG).** The back-door criterion is sufficient but not necessary, and it applies only to DAGs. Perković et al. give a criterion for all four graph types. Z satisfies it relative to (X, Y) in G if (Perković et al. 2018, Definition 4, p. 9):

1. **Amenability:** G is adjustment amenable relative to (X, Y). This condition does not depend on Z.
2. **Forbidden set:** Z contains no node of the forbidden set Forb(X, Y, G).
3. **Blocking:** Z blocks all proper definite status non-causal paths from X to Y.

This criterion is sound and complete: Z is an adjustment set if and only if it satisfies the criterion (Perković et al. 2018, Theorem 5, p. 10). If G is not amenable, no adjustment set exists.

## Pseudo-code

```text
Input:  graph G (DAG, CPDAG, MAG or PAG), exposure X, outcome Y
Output: an adjustment set, or "none"

1  if G is not adjustment amenable relative to (X, Y):  return none
2  F <- Forb(X, Y, G)
3  Z <- (possible ancestors of X and Y) minus (X, Y, F)        # the "canonical" candidate
4  if Z blocks all proper definite status non-causal paths from X to Y:  return Z
5  return none
```

## Properties

- If any adjustment set exists, the canonical set of step 3 is one (Perković et al. 2018, Section 4).
- Minimal adjustment sets also exist and can be smaller. ETIA reports both the canonical and the minimal sets (Biza et al. 2025, p. 71).

## In ETIA-JAX

**Status:** planned (increment 10).

- **Plan.** Increment 10 ports the CRV module. ETIA finds the canonical and the minimal adjustment sets with the R packages pcalg and dagitty (Biza et al. 2025, p. 71). ETIA-JAX plans a Python version of the generalized adjustment criterion.

## References

- Pearl, J. (2009). *Causality: Models, Reasoning, and Inference*, 2nd edition. Cambridge University Press.
- Perković, E., Textor, J., Kalisch, M. and Maathuis, M. H. (2018). Complete graphical characterization and construction of adjustment sets in Markov equivalence classes of ancestral graphs. *Journal of Machine Learning Research* 18(220): 1–62. [JMLR](https://jmlr.org/papers/v18/16-319.html)
- Biza, K., Ntroumpogiannis, A., Triantafillou, S. and Tsamardinos, I. (2025). ETIA: Towards an automated causal discovery pipeline. In *Discovery Science (DS 2024)*, LNAI 15244, 65–80. Springer. [doi:10.1007/978-3-031-78980-9_5](https://doi.org/10.1007/978-3-031-78980-9_5)

**Not verified.** Step 3 of the pseudo-code summarizes the constructive set of Perković et al. (2018, Theorem 7 and Section 4). I did not check its exact definition for PAGs.

## See also

[[Do-Calculus]] · [[IDA]] · [[Path-Queries]] · [[PAG]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
