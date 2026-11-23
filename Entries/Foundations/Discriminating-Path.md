<!-- meta
title: Discriminating path
kind: concept
group: Orientation rules
text: draft
-->

<sub>Tags: concept · [Foundations](Foundations) · Orientation rules · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

A path that decides whether a node is a collider on it. Rule R4 of FCI uses it.

## Description

A path $\pi = \langle X_l, \dots, X_j, X_b, X_p \rangle$ in a mixed graph is a **discriminating path for $X_b$** if (Colombo et al. 2012, Section 2.1):

1. $\pi$ has at least three edges,
2. $X_b$ is not an end node of $\pi$, and it is adjacent to $X_p$ on $\pi$,
3. $X_l$ is not adjacent to $X_p$, and each node between $X_l$ and $X_b$ is a collider on $\pi$ and a parent of $X_p$.

**Why it matters.** For an unshielded triple, the separating set of its ends decides whether the middle node is a collider. A shielded triple $\langle X_j, X_b, X_p \rangle$ has no such separating set. A discriminating path gives one: the separating set of $X_l$ and $X_p$. If $X_b$ is in it, $X_b$ is a non-collider on the path. Otherwise $X_b$ is a collider. Rule R4 of the [[Zhang-Orientation-Rules]] uses this test.

**Example.** In $\langle D, A, B, C \rangle$ with $D \ast\!\!\to A \leftarrow\!\!\ast\, B$, $A \to C$, and D and C not adjacent, the path is discriminating for B.

## Pseudo-code

```text
Input:  graph G, nodes a, b, c with a adjacent to b, b *-> a, a -> c
Output: the first node d of a discriminating path <d, ..., a, b, c> for b, or none

1  queue <- [a];  visited <- {b, c}
2  while queue is not empty:
3      v <- next node of the queue
4      for each node d adjacent to v with d *-> v, d not visited:
5          if d is not adjacent to c:  return d
6          if d is a collider on the path and d -> c:  add d to the queue
7      mark v as visited
8  return none
```

## Properties

- A breadth-first search finds the shortest discriminating paths first.
- [[RFCI]] makes additional tests before it uses a discriminating path, so that its orientations stay sound without the Possible-D-SEP step (Colombo et al. 2012, Lemma 3.2).

ETIA-JAX has code for this concept: `etia_jax.graphs.orientation.find_discriminating_path` (breadth-first, as in Tetrad).

## References

- Colombo, D., Maathuis, M. H., Kalisch, M. and Richardson, T. S. (2012). Learning high-dimensional directed acyclic graphs with latent and selection variables. *Annals of Statistics* 40(1): 294–321. [doi:10.1214/11-AOS940](https://doi.org/10.1214/11-AOS940)
- Zhang, J. (2008a). On the completeness of orientation rules for causal discovery in the presence of latent confounders and selection bias. *Artificial Intelligence* 172(16–17): 1873–1896. [doi:10.1016/j.artint.2008.08.001](https://doi.org/10.1016/j.artint.2008.08.001)

## See also

[[Zhang-Orientation-Rules]] · [[FCI]] · [[RFCI]] · [[PAG]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
