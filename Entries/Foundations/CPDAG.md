<!-- meta
title: CPDAG
kind: concept
group: Equivalence classes
text: draft
-->

<sub>Tags: concept · [Foundations](Foundations) · Equivalence classes · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

The graph that represents a Markov equivalence class of DAGs: an edge is directed when all DAGs in the class agree on its direction.

## Description

Let $\mathcal{E}(G)$ be the [[Markov-Equivalence]] class of a DAG $G$. An edge $X \to Y$ of $G$ is **compelled** if it has this orientation in every DAG of $\mathcal{E}(G)$. Otherwise it is **reversible** (Chickering 2002, p. 511). The **completed partially directed acyclic graph** (CPDAG) of the class has a directed edge for each compelled edge. It has an undirected edge for each reversible edge (Chickering 2002, p. 513).

Other names for the same graph are *pattern* (Spirtes et al. 2000) and *essential graph*.

**Construction from a DAG.**

1. Keep the skeleton of $G$.
2. Orient the unshielded colliders $X \to Y \leftarrow W$ of $G$. Make all other edges undirected.
3. Apply the [[Meek-Rules]] R1 to R3 until no rule applies.

Meek proves that step 3 gives the maximally oriented graph, that is, the CPDAG (Meek 1995, Theorem 3, p. 406).

## Pseudo-code

```text
Input:  DAG G
Output: CPDAG C

1  C <- skeleton of G, all edges undirected
2  for each triple X -> Y <- W in G with X, W not adjacent:
3      orient X -> Y <- W in C
4  repeat
5      apply Meek rules R1, R2, R3 to C
6  until no edge changes
7  return C
```

## Properties

- Each CPDAG represents exactly one equivalence class, and each class has exactly one CPDAG.
- The directed part of a CPDAG has no directed cycle. The undirected part is a union of chordal graphs.
- [[PC]] and [[FGES]] give a CPDAG. With a correct CI oracle or a consistent score in the large sample limit, the CPDAG is that of the correct DAG.

ETIA-JAX has code for this concept: `etia_jax.graphs.convert.dag_to_cpdag`. On 60 random graphs, its CPDAGs are the same as those of Tetrad (README, increment 1). An undirected edge has the marks tail-tail ([[Graph-Encoding]]).

## References

- Chickering, D. M. (2002). Optimal structure identification with greedy search. *Journal of Machine Learning Research* 3: 507–554. [JMLR](https://jmlr.org/papers/v3/chickering02b.html)
- Meek, C. (1995). Causal inference and causal explanation with background knowledge. In *Proceedings of the 11th Conference on Uncertainty in Artificial Intelligence (UAI)*, 403–410. [arXiv:1302.4972](https://arxiv.org/abs/1302.4972)
- Spirtes, P., Glymour, C. and Scheines, R. (2000). *Causation, Prediction, and Search*, 2nd edition. MIT Press.

## See also

[[Markov-Equivalence]] · [[Meek-Rules]] · [[PC]] · [[FGES]] · [[PAG]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
