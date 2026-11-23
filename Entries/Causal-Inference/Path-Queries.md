<!-- meta
title: Path queries
kind: procedure
jax: planned (increment 10)
text: draft
-->

<sub>Tags: procedure · [Causal inference](Family-Causal-Inference) · ETIA-JAX: planned (increment 10) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

Queries for directed, bidirected and possibly directed paths between variables in a DAG, CPDAG, MAG or PAG.

## Description

After a search, a user often asks local questions about two variables, for example an exposure E and a target T. The answers come from the paths between them in the estimated graph (Biza et al. 2025, p. 67):

- A **directed (causal) path** from E to T has only directed edges that point away from E. In a DAG, it means that E is a cause of T.
- A **possibly directed path** in a PAG could become a directed path when its circles change to suitable tails or arrowheads (Zhang 2008b, p. 1445).
- A **bidirected path** has only bidirected edges. In a MAG, it indicates latent confounding.
- A **collider path** is a path on which each inner node is a collider. The nodes that a collider path reaches from X are part of the [[Markov-Blanket]] of X in a MAG.

ETIA lists all paths between E and T up to a length k, and groups them by category. It shows each group as a subgraph with its confidence (Biza et al. 2025, p. 74).

## Pseudo-code

```text
Input:  mark matrix G, nodes E and T, maximum length k, path type
Output: list of paths

1  paths <- []
2  depth-first search from E over simple paths of length <= k:
3      extend a path only with an edge that agrees with the path type
4          (directed: tail at the current node and arrowhead at the next node;
5           possibly directed: no arrowhead at the current node; bidirected: arrowheads at both)
6      when the path reaches T: append it to paths
7  return paths
```

## Properties

- The number of simple paths can grow exponentially with the length. Thus the length limit k is important.
- In a CPDAG or a PAG, a "possibly directed" path does not prove a causal effect. Only a directed path with visible edges does.

## In ETIA-JAX

**Status:** planned (increment 10).

- **Plan.** Increment 10 ports the CRV queries of ETIA (`one_directed_path`, `one_bidirected_path`, `one_potentially_directed_path`, `one_path_anytype`).

## References

- Biza, K., Ntroumpogiannis, A., Triantafillou, S. and Tsamardinos, I. (2025). ETIA: Towards an automated causal discovery pipeline. In *Discovery Science (DS 2024)*, LNAI 15244, 65–80. Springer. [doi:10.1007/978-3-031-78980-9_5](https://doi.org/10.1007/978-3-031-78980-9_5)
- Zhang, J. (2008b). Causal reasoning with ancestral graphs. *Journal of Machine Learning Research* 9: 1437–1474. [JMLR](https://jmlr.org/papers/v9/zhang08a.html)

## See also

[[Bootstrap-Edge-Confidence]] · [[Adjustment-Sets]] · [[PAG]] · [[Markov-Blanket]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
