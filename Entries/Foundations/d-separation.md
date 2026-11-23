<!-- meta
title: d-separation
kind: concept
text: draft
-->

<sub>Tags: concept · [Foundations](Foundations) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

A graphical criterion that tells which conditional independences a DAG implies. m-separation extends it to MAGs.

## Description

Let $G$ be a DAG, X and Y two nodes, and W a set of nodes without X and Y. X and Y are **d-separated given W** if no path U between X and Y satisfies both conditions (Spirtes et al. 2000, Section 2.3.4, p. 14):

1. each collider on U is in W or has a descendant in W, and
2. no other node on U is in W.

A path that satisfies both conditions is *d-connecting* (or *active*) given W. Pearl gives the same criterion in terms of blocked paths (Pearl 2009, Definition 1.2.3, p. 16). A set Z blocks a path in two cases:

- the path has a non-collider in Z, or
- the path has a collider that is not in Z and has no descendant in Z.

Two sets of nodes $\mathbf{X}$ and $\mathbf{Y}$ are d-separated given W when each node of $\mathbf{X}$ is d-separated from each node of $\mathbf{Y}$ given W.

**m-separation.** In a [[MAG]], the same definition with the colliders of a mixed graph (edges $\to$ and $\leftrightarrow$) gives m-separation (Zhang 2008b, Definition 2, p. 1442).

## Pseudo-code

The reachability ("Bayes-ball") method finds all nodes that are d-connected to x given Z in linear time.

```text
Input:  DAG G, node x, set Z
Output: the set of nodes d-connected to x given Z

1  A <- Z and all ancestors of Z
2  visit (x, up)                                    # "up": we arrived from a child
3  while a pair (v, d) is not processed:
4      if v not in Z: add v to the result
5      if d = up and v not in Z:
6          visit (parent, up) for each parent; visit (child, down) for each child
7      if d = down:
8          if v not in Z: visit (child, down) for each child
9          if v in A:     visit (parent, up) for each parent   # active collider
10 return the result without x
```

## Properties

- **Soundness and completeness.** If X and Y are d-separated given Z in G, then $X \perp Y \mid Z$ in every distribution that factorizes according to G. If they are d-connected, then some such distribution has $X \not\perp Y \mid Z$ (Pearl 2009, Theorem 1.2.4, p. 18).
- **Oracle.** A d-separation test on the correct graph can take the place of a CI test. With such an oracle, a correct search algorithm must find the correct equivalence class.

ETIA-JAX has code for this concept: `etia_jax.graphs.separation` (`d_separated`, and `DSepOracle`, which the oracle tests of all searches use).

## References

- Spirtes, P., Glymour, C. and Scheines, R. (2000). *Causation, Prediction, and Search*, 2nd edition. MIT Press.
- Pearl, J. (2009). *Causality: Models, Reasoning, and Inference*, 2nd edition. Cambridge University Press.
- Zhang, J. (2008b). Causal reasoning with ancestral graphs. *Journal of Machine Learning Research* 9: 1437–1474. [JMLR](https://jmlr.org/papers/v9/zhang08a.html)

## See also

[[Causal-DAG]] · [[Causal-Markov-Condition]] · [[Faithfulness]] · [[MAG]] · [[Markov-Equivalence]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
