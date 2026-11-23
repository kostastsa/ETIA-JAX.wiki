<!-- meta
title: RFCI
kind: algorithm
jax: done (increment 4, `etia_jax.search.fci.rfci`)
text: draft
-->

<sub>Tags: algorithm · [Constraint-based search](Family-Constraint-Based) · ETIA-JAX: done (increment 4) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

Really fast causal inference: an FCI variant without the Possible-D-SEP step.

## Assumptions

- The same as [[FCI]]: latent confounders and selection variables can exist.

## Description

The Possible-D-SEP step makes FCI slow for large graphs. RFCI omits it (Colombo et al. 2012, Section 3.2, Algorithm 3.2). In its place, RFCI makes a few extra tests before it orients a collider or uses a discriminating path:

1. **Skeleton.** The skeleton step of PC, with separating sets.
2. **Unshielded triples (Lemma 3.1).** Take an unshielded triple $\langle X_i, X_j, X_k \rangle$. Let S be the separating set of $X_i$ and $X_k$, with $X_j \notin S$. RFCI tests if $X_i, X_j$ are dependent given S, and if $X_j, X_k$ are dependent given S. If both dependences hold, it orients $X_i \ast\!\!\to X_j \leftarrow\!\!\ast\, X_k$. If an independence holds, it removes that edge and updates the list of triples.
3. **Orientation.** The rules R1 to R10, with R4 modified by Lemma 3.2: before RFCI orients on a discriminating path, it checks with extra tests that the path is still valid (Colombo et al. 2012, Section 3.2).

## Pseudo-code

```text
Input:  variables V, CI test ci, level alpha
Output: RFCI-PAG

1  (G, sep) <- FAS(V, ci, alpha)
2  L <- list of unshielded triples of G
3  while L is not empty:
4      take (Xi, Xj, Xk) from L with Xj not in sep(Xi, Xk)
5      if ci(Xi, Xj, sep(Xi, Xk)) and ci(Xj, Xk, sep(Xi, Xk)) both show dependence:
6          orient Xi *-> Xj <-* Xk
7      else:  remove the independent edge, store its separating set, add new triples to L
8  apply R1 to R10, with the extra tests of Lemma 3.2 before each use of R4
9  return G
```

## Properties

- **Speed.** RFCI is much faster than FCI. The output is slightly less informative, in particular about conditional independences (Colombo et al. 2012, abstract).
- **Soundness.** In the oracle version, each causal statement in the RFCI output is correct. The output can have extra edges that FCI removes (Colombo et al. 2012, Section 3.2).
- **Same output for a class of graphs.** For some graphs, FCI and RFCI give the same output (Colombo et al. 2012, Section 3.4).
- **Consistency.** RFCI is consistent in sparse high-dimensional settings (Colombo et al. 2012, Section 4.2).

## In ETIA-JAX

**Status:** done (increment 4). Code: `etia_jax.search.fci.rfci`.

- **Call.** `etia_jax.search.fci.rfci(ci, alpha=0.05)`.
- **Two modes.** The default is the algorithm of Colombo et al. (2012). With `tetrad_compat=True`, the search copies Tetrad 7.6.5 `Rfci`. With the d-separation oracle, the default mode is sound (README, increment 4).

## References

- Colombo, D., Maathuis, M. H., Kalisch, M. and Richardson, T. S. (2012). Learning high-dimensional directed acyclic graphs with latent and selection variables. *Annals of Statistics* 40(1): 294–321. [doi:10.1214/11-AOS940](https://doi.org/10.1214/11-AOS940)

## See also

[[FCI]] · [[CFCI]] · [[FCI-Max]] · [[Discriminating-Path]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
