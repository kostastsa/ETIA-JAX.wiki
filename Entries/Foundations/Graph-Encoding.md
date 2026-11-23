<!-- meta
title: Graph encoding
kind: concept
text: draft
-->

<sub>Tags: concept · [Foundations](Foundations) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

The mark matrix of ETIA and Tetrad: G[i, j] is the mark at j on the edge i - j (0 none, 1 circle, 2 arrowhead, 3 tail).

## Description

ETIA and ETIA-JAX store each graph (DAG, CPDAG, MAG or PAG) as one integer matrix $G$ of size $p \times p$. The entry $G[i, j]$ is the **mark at the end j** of the edge between i and j:

| Value | Mark at j |
|---|---|
| 0 | no edge |
| 1 | circle |
| 2 | arrowhead |
| 3 | tail |

The two entries $G[i, j]$ and $G[j, i]$ together give the edge:

| Edge | $G[i, j]$ | $G[j, i]$ |
|---|---|---|
| i → j | 2 | 3 |
| i ↔ j | 2 | 2 |
| i — j (undirected edge of a CPDAG) | 3 | 3 |
| i o→ j | 2 | 1 |
| i o–o j | 1 | 1 |

The marks are those of the PAG literature: a [[PAG]] uses tails, arrowheads and circles (Zhang 2008b, Definition 3, p. 1444).

## Properties

- One format holds all graph types. Thus the same comparison code ([[Graph-Metrics]]) works on CPDAGs and PAGs.
- An undirected edge of a [[CPDAG]] is tail-tail, as in Tetrad. Some other libraries use a different value for it.

ETIA-JAX has code for this concept: `etia_jax.graphs.encoding` (the constants `NONE`, `CIRCLE`, `ARROW`, `TAIL`, and `adj_to_marks` for a DAG).

## References

- Zhang, J. (2008b). Causal reasoning with ancestral graphs. *Journal of Machine Learning Research* 9: 1437–1474. [JMLR](https://jmlr.org/papers/v9/zhang08a.html)

## See also

[[CPDAG]] · [[PAG]] · [[Graph-Metrics]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
