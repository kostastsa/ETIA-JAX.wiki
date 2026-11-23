<!-- meta
title: Background knowledge
kind: procedure
jax: done (increment 6, `etia_jax.search.knowledge`)
text: draft
-->

<sub>Tags: procedure · [Foundations](Foundations) · ETIA-JAX: done (increment 6) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

Required and forbidden edges, and tiers (for example time steps), that a search must obey.

## Description

Data alone often leave edges unoriented. A user can add **background knowledge**: facts about the causal structure that come from outside the data. Meek studies two kinds (Meek 1995, p. 404):

- **Forbidden edges:** $A \to B$ is not in the graph.
- **Required edges:** $A \to B$ is in the graph.

**Tiers.** A common form is a sequence of tiers $T_0, T_1, \dots$. An edge from a node of a later tier into a node of an earlier tier is forbidden. Time gives such tiers: a variable at time t cannot cause a variable at time t − 1.

A search uses the knowledge in two places:

1. **Skeleton step.** A forbidden edge can reduce the conditioning sets. For example, Tetrad uses only the possible parents of a node as candidates.
2. **Orientation step.** The search orients the edges that the knowledge fixes, then it applies the orientation rules. With knowledge, the [[Meek-Rules]] need R4.

## Pseudo-code

```text
Input:  graph G after the collider step, forbidden edges F
Output: G with the knowledge applied

1  for each edge A - B in G:
2      if A -> B is in F:  orient B -> A
3  apply the orientation rules (R1 to R4 for a CPDAG)
4  return G
```

## Properties

- **Completeness.** Let the knowledge agree with the pattern of some DAG. Then the rules R1 to R4, with the orientations of the knowledge, give the maximally oriented graph for that knowledge (Meek 1995, Theorem 4, p. 406).
- **Consistency check.** Knowledge can disagree with the data. Then no DAG agrees with both, and Meek's algorithm reports a failure (Meek 1995, p. 405).

## In ETIA-JAX

**Status:** done (increment 6). Code: `etia_jax.search.knowledge`.

- **Class.** `etia_jax.search.knowledge.Knowledge(tiers)`. Tier 0 is the oldest. An edge from a later tier into an earlier tier is forbidden. ETIA-JAX supports tiers only, as ETIA does. `Knowledge.time_lagged(p, n_lags)` makes the tiers of a lagged table.
- **Used by.** [[PC]], [[CPC]], the FCI family, [[FGES]] and [[GFCI]] take `knowledge=`. The time-series searches use it ([[SVAR-FCI]], [[SVAR-GFCI]]).
- **Tetrad mode.** Tetrad keeps Meek R4 off with knowledge, and FCI-Max, RFCI and CFCI give an empty knowledge to their final orientation (README, increment 6).

## References

- Meek, C. (1995). Causal inference and causal explanation with background knowledge. In *Proceedings of the 11th Conference on Uncertainty in Artificial Intelligence (UAI)*, 403–410. [arXiv:1302.4972](https://arxiv.org/abs/1302.4972)

## See also

[[Meek-Rules]] · [[SVAR-FCI]] · [[PC]] · [[Family-Time-Series]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
