<!-- meta
title: BOSS
kind: algorithm
group: Searches
jax: no
text: draft
-->

<sub>Tags: algorithm · [Scores and score-based search](Family-Score-Based) · Searches · ETIA-JAX: no · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

Best order score search: a search over variable orders with grow-shrink trees.

## Assumptions

- [[Causal-Sufficiency]]. A decomposable score such as [[SEM-BIC]].

## Description

BOSS is a permutation-based algorithm that learns a Markov equivalence class of DAGs (Andrews et al. 2023). Like [[GRaSP]], it searches over orders of the variables. For a given order, the best parent set of each variable comes from the earlier variables.

Two parts make BOSS fast:

1. **Best order search.** BOSS moves one variable at a time to the position that gives the best total score. It repeats this until no move improves the score.
2. **Grow-shrink trees (GSTs).** A GST stores the results of grow-shrink searches for the parents of a variable. A new order reuses the stored results, so BOSS avoids redundant score computations (Andrews et al. 2023, Section 3).

## Pseudo-code

```text
Input:  score S, variables V
Output: CPDAG

1  pi <- an initial order;  build one grow-shrink tree per variable
2  repeat
3      for each variable X:
4          for each position k:  s_k <- total score of pi with X moved to k (parents from the GSTs)
5          move X to the position with the best s_k
6  until no move improves the score
7  return CPDAG of the DAG of pi
```

## Properties

- Andrews et al. report state-of-the-art accuracy and run times, and they apply BOSS to resting-state fMRI data with many variables (Andrews et al. 2023, abstract).
- BOSS is available in the Tetrad project.

## In ETIA-JAX

**Status:** not in ETIA-JAX and not planned. ETIA does not have this item.

## References

- Andrews, B., Ramsey, J., Sanchez-Romero, R., Camchong, J. and Kummerfeld, E. (2023). Fast scalable and accurate discovery of DAGs using the best order score search and grow-shrink trees. In *Advances in Neural Information Processing Systems 36 (NeurIPS)*. [arXiv:2310.17679](https://arxiv.org/abs/2310.17679)

## See also

[[GRaSP]] · [[FGES]] · [[SEM-BIC]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
