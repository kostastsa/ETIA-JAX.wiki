<!-- meta
title: GRaSP
kind: algorithm
group: Searches
jax: no
text: draft
-->

<sub>Tags: algorithm · [Scores and score-based search](Family-Score-Based) · Searches · ETIA-JAX: no · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

Greedy relaxations of the sparsest permutation: a search over variable orders.

## Assumptions

- [[Causal-Sufficiency]].
- Weaker than faithfulness: GRaSP2 is correct under assumptions that permit some violations of faithfulness (Lam et al. 2022).

## Description

Each order (permutation) $\pi$ of the variables gives one DAG. The parents of a variable are the earlier variables that it depends on, given the other earlier variables. The **sparsest permutation** (SP) algorithm takes the order whose DAG has the fewest edges. SP is correct under assumptions weaker than faithfulness, but it checks all $p!$ orders.

GRaSP replaces the exhaustive search with a greedy search over orders. Its basic move is a **tuck**: it moves a variable to an earlier position, together with the ancestors that must move with it. GRaSP has three tiers (Lam et al. 2022, Section 1):

- GRaSP0: basically equivalent to TSP (triangle SP),
- GRaSP1: basically equivalent to ESP (edge SP),
- GRaSP2: a new relaxation that can tuck any edge.

A higher tier gives a gradual relaxation of the assumptions. In practice, GRaSP uses a score (for example BIC) in place of the edge count.

## Pseudo-code

```text
Input:  score S (or CI test), variables V, depth
Output: DAG (and its CPDAG)

1  pi <- an initial order;  G <- DAG of pi (parents chosen by S)
2  repeat
3      for each edge Y -> X of G (in a random order):
4          pi' <- tuck(pi, X, Y)                     # move X before Y with its required ancestors
5          if score(DAG of pi') > score(G) (or equal, up to the depth): pi <- pi';  G <- DAG of pi
6  until no tuck improves the score
7  return CPDAG of G
```

## Properties

- GRaSP2 scales to at least 100 variables with consistently accurate results in the simulations of Lam et al. (2022).
- The search over orders avoids the CPDAG operators of GES. [[BOSS]] continues this line with faster data structures.

## In ETIA-JAX

**Status:** not in ETIA-JAX and not planned. ETIA does not have this item.

## References

- Lam, W.-Y., Andrews, B. and Ramsey, J. (2022). Greedy relaxations of the sparsest permutation algorithm. In *Proceedings of the 38th Conference on Uncertainty in Artificial Intelligence (UAI)*, PMLR 180: 1052–1062. [arXiv:2206.05421](https://arxiv.org/abs/2206.05421)

## See also

[[BOSS]] · [[FGES]] · [[Faithfulness]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
