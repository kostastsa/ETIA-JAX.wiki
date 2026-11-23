<!-- meta
title: MMHC
kind: algorithm
jax: no
text: draft
-->

<sub>Tags: algorithm · [Hybrid search](Family-Hybrid) · ETIA-JAX: no · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

Max-min hill climbing: MMPC finds the skeleton, then a hill-climbing search orients it.

## Assumptions

- [[Causal-Sufficiency]] and faithfulness for the skeleton phase.
- A score for the orientation phase, for example [[BDeu]].

## Description

MMHC is a hybrid algorithm with two phases (Tsamardinos et al. 2006, p. 33):

1. **Skeleton.** The local algorithm **MMPC** (max-min parents and children) finds the candidate parents and children of each variable with CI tests. A variable enters the candidate set when it has the maximum of the minimum associations with the target, given subsets of the current set. A backward phase removes false members. The union of the candidate sets gives the skeleton.
2. **Orientation.** A greedy Bayesian-scoring hill-climbing search (add, delete or reverse an edge, with a tabu list) orients the edges. The search adds only edges that are in the skeleton.

## Pseudo-code

```text
Input:  data, CI test, score S
Output: DAG

1  for each variable T:  CPC(T) <- MMPC(T)                 # candidate parents and children
2  skeleton <- {X - Y : X in CPC(Y) and Y in CPC(X)}
3  G <- empty DAG
4  repeat                                                # constrained hill climbing with tabu list
5      apply the add / delete / reverse operation with the best score gain,
6      where add uses only skeleton edges
7  until no improvement within the tabu limit
8  return G
```

## Properties

- The skeleton phase is sound in the sample limit. The orientation phase is a heuristic search (Tsamardinos et al. 2006, p. 33).
- In the large simulation study of Tsamardinos et al., MMHC is on average more accurate than the other algorithms of the study (Tsamardinos et al. 2006, abstract).
- MMPC also gives a local answer: the parents and children of one target, without the full graph.

## In ETIA-JAX

**Status:** not in ETIA-JAX and not planned. ETIA does not have this item.

The skeleton phase uses the same local search as the feature selection methods of ETIA ([[Markov-Blanket]]).

## References

- Tsamardinos, I., Brown, L. E. and Aliferis, C. F. (2006). The max-min hill-climbing Bayesian network structure learning algorithm. *Machine Learning* 65(1): 31–78. [doi:10.1007/s10994-006-6889-7](https://doi.org/10.1007/s10994-006-6889-7)

## See also

[[FGES]] · [[GFCI]] · [[Markov-Blanket]] · [[SES]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
