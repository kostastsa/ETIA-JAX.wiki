<!-- meta
title: Zhang orientation rules
kind: procedure
group: Orientation rules
jax: done (increment 4, `etia_jax.graphs.orientation.fci_orient`)
text: draft
-->

<sub>Tags: procedure · [Foundations](Foundations) · Orientation rules · ETIA-JAX: done (increment 4) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

The rules R0 to R10 that orient the marks of a PAG. With them, FCI is complete.

## Description

After the skeleton step, [[FCI]] has a graph with circle marks. The orientation rules change circles into arrowheads or tails when all [[MAG]]s that agree with the independences have the same mark. A star (\*) below stands for any mark. The rules are those of Zhang (2008a). Colombo et al. (2012, Algorithm 3.1, Step 5) use the same rules R1 to R10.

**R0 (unshielded colliders).** For an unshielded triple $\alpha \ast\!\!-\!\!\ast\, \beta \ast\!\!-\!\!\ast\, \gamma$, orient $\alpha \ast\!\!\to \beta \leftarrow\!\!\ast\, \gamma$ when $\beta$ is not in the separating set of $\alpha$ and $\gamma$.

**Arrowhead rules.**

- **R1.** If $\alpha \ast\!\!\to \beta \circ\!\!-\!\!\ast\, \gamma$ and $\alpha, \gamma$ are not adjacent, orient $\beta \to \gamma$.
- **R2.** If $\alpha \to \beta \ast\!\!\to \gamma$ or $\alpha \ast\!\!\to \beta \to \gamma$, and $\alpha \ast\!\!-\!\!\circ\, \gamma$, orient $\alpha \ast\!\!\to \gamma$.
- **R3.** If $\alpha \ast\!\!\to \beta \leftarrow\!\!\ast\, \gamma$, $\alpha \ast\!\!-\!\!\circ\, \theta \circ\!\!-\!\!\ast\, \gamma$, $\alpha, \gamma$ are not adjacent, and $\theta \ast\!\!-\!\!\circ\, \beta$, orient $\theta \ast\!\!\to \beta$.
- **R4 (discriminating path).** If $\langle \theta, \dots, \alpha, \beta, \gamma \rangle$ is a [[Discriminating-Path]] for $\beta$ and $\beta \circ\!\!-\!\!\ast\, \gamma$: when $\beta$ is in the separating set of $\theta$ and $\gamma$, orient $\beta \to \gamma$. Otherwise orient $\alpha \leftrightarrow \beta \leftrightarrow \gamma$.

**Rules for selection bias (R5 to R7).** These rules make undirected and tail marks. They are necessary only when selection variables can exist.

**Tail rules (no selection bias).**

- **R8.** If $\alpha \to \beta \to \gamma$, or $\alpha -\!\!\circ\, \beta \to \gamma$ (a tail at $\alpha$ and a circle at $\beta$), and $\alpha \circ\!\!\to \gamma$, orient $\alpha \to \gamma$.
- **R9.** If $\alpha \circ\!\!\to \gamma$, and an uncovered possibly directed path $\langle \alpha, \beta, \theta, \dots, \gamma \rangle$ goes from $\alpha$ to $\gamma$ with $\beta$ and $\gamma$ not adjacent, orient $\alpha \to \gamma$.
- **R10.** Let $\alpha \circ\!\!\to \gamma$ and $\beta \to \gamma \leftarrow \theta$. Let $p_1$ and $p_2$ be uncovered possibly directed paths from $\alpha$ to $\beta$ and from $\alpha$ to $\theta$. If their second nodes $\mu$ and $\omega$ are distinct and not adjacent, orient $\alpha \to \gamma$.

A path is *uncovered* when each pair of nodes at distance two on it is not adjacent.

## Pseudo-code

```text
Input:  graph G after R0, separating sets sep
Output: PAG

1  repeat
2      apply R1, R2, R3, R4 until no change
3      apply R8, R9, R10 (and R1 to R4 again) until no change
4  until no change
5  return G
```

## Properties

- **Arrowhead completeness.** R0 to R4 give all invariant arrowheads.
- **Completeness.** With R5 to R10 as well, FCI finds the PAG: each mark that is the same in all MAGs of the class is oriented (Zhang 2008a).
- **Finite data.** As with the [[Meek-Rules]], conflicting results can depend on the order of the rules.

## In ETIA-JAX

**Status:** done (increment 4). Code: `etia_jax.graphs.orientation.fci_orient`.

- **Call.** `etia_jax.graphs.orientation.fci_orient(G, is_noncollider, complete=True)` applies R1 to R4 to a fixed point, then R8 to R10 with R1 to R4. The functions `fci_r1` to `fci_r10` implement the single rules.
- **Used by.** [[FCI]], [[RFCI]], [[CFCI]], [[FCI-Max]], [[GFCI]], and `mag_to_pag`.
- **Tetrad mode.** Tetrad 7.6.5 also uses R5 to R7. Its R10 never changes a mark, because of a defect, and its R4 accepts only the shortest discriminating paths (README, increment 4).

## References

- Zhang, J. (2008a). On the completeness of orientation rules for causal discovery in the presence of latent confounders and selection bias. *Artificial Intelligence* 172(16–17): 1873–1896. [doi:10.1016/j.artint.2008.08.001](https://doi.org/10.1016/j.artint.2008.08.001)
- Colombo, D., Maathuis, M. H., Kalisch, M. and Richardson, T. S. (2012). Learning high-dimensional directed acyclic graphs with latent and selection variables. *Annals of Statistics* 40(1): 294–321. [doi:10.1214/11-AOS940](https://doi.org/10.1214/11-AOS940)

**Not verified.** Zhang (2008a) is not in the corpus. The statements of R1 to R10 follow Colombo et al. (2012) for R4 and the ETIA-JAX code for the other rules. I could not compare them with the text of Zhang (2008a).

## See also

[[FCI]] · [[PAG]] · [[Discriminating-Path]] · [[Meek-Rules]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
