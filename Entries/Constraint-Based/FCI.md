<!-- meta
title: FCI
kind: algorithm
jax: done (increment 4, `etia_jax.search.fci.fci`)
text: draft
-->

<sub>Tags: algorithm · [Constraint-based search](Family-Constraint-Based) · ETIA-JAX: done (increment 4) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

The fast causal inference algorithm. It finds a PAG and permits latent confounders and selection bias.

## Assumptions

- The [[Causal-Markov-Condition]] and [[Faithfulness]] for the causal DAG over the observed, latent and selection variables.
- FCI does not need [[Causal-Sufficiency]]. Latent common causes and selection bias can exist (Spirtes, Meek and Richardson 1995).
- The CI test gives correct decisions.

## Description

The output of FCI is a [[PAG]]. A PAG represents the Markov equivalence class of [[MAG]]s of the observed variables. The edge marks are:

- an arrowhead or a tail, when all MAGs in the class have this mark.
- a circle, when the class contains MAGs with an arrowhead and MAGs with a tail at this mark.

FCI has four steps (Spirtes et al. 2000, Section 6.7, p. 138).

1. **First skeleton.** The [[FAS]] step of [[PC]] gives a skeleton and the separating sets. All marks are circles.
2. **First colliders (R0).** For each unshielded triple X *-* Y *-* W, orient $X \ast\!\!\to Y \leftarrow\!\!\ast W$ when Y is not in $\mathrm{sep}(X, W)$.
3. **Possible-D-SEP.** Latent variables can make two nodes dependent given all subsets of their adjacent nodes, but independent given another set. For each edge X - Y, FCI tests the subsets of $\mathrm{Possible\text{-}D\text{-}SEP}(X, Y)$. This set uses the colliders of step 2. When a test accepts independence, FCI removes the edge. Then it sets all marks to circles again and repeats R0.
4. **Orientation.** Apply the [[Zhang-Orientation-Rules]] R1 to R4 and R8 to R10 until no rule changes the graph. R4 uses [[Discriminating-Path]]s. R5 to R7 apply only when selection bias can exist.

With the rules of Zhang, FCI is complete: each mark that is the same in all MAGs of the class is oriented (Zhang 2008a).

## Pseudo-code

```text
Input:  observed variables V, CI test ci, level alpha
Output: PAG G

1   (G, sep) <- FAS(V, ci, alpha)                   # skeleton of PC-stable
2   set each mark of G to circle  (X o-o Y)
3   R0(G, sep)                                      # unshielded colliders
4   for each edge X *-* Y in G:
5       for each S in subsets of PDS(G, X, Y), by increasing size:
6           if ci(X, Y, S) gives p > alpha:
7               remove X *-* Y;  sep(X, Y) <- S;  break
8   set each mark of G to circle
9   R0(G, sep)
10  repeat
11      apply R1, R2, R3, R4 (discriminating paths)
12      apply R8, R9, R10                            # tails (Zhang 2008a)
13  until no change
14  return G

R0(G, sep): for each X *-* Y *-* W with X, W not adjacent:
               if Y not in sep(X, W):  orient X *-> Y <-* W
```

## Properties

- **Soundness and completeness.** With a CI oracle, FCI finds the correct PAG (Spirtes, Meek and Richardson 1995, Zhang 2008a).
- **Cost.** The Possible-D-SEP step can test very many sets. For large graphs, it is the most expensive step. [[RFCI]] omits it (Colombo et al. 2012).
- **Consistency.** FCI and RFCI are consistent for sparse high-dimensional Gaussian models (Colombo et al. 2012).

## Variants

- [[RFCI]]: no Possible-D-SEP step, and extra tests in R0. Faster, slightly less informative.
- [[CFCI]]: the conservative collider rule of [[CPC]].
- [[FCI-Max]]: the Max-P rule for the colliders.
- [[GFCI]]: FGES gives the first skeleton.
- [[SVAR-FCI]] and [[LPCMCI]]: time-series versions.

## In ETIA-JAX

**Status:** done (increment 4). Code: `etia_jax.search.fci.fci`.

- **Call.** `fci(ci, alpha=0.05)` returns the mark matrix of the PAG. `ci` is a CI test or the d-separation oracle.
- **Possible-D-SEP.** The step uses only the nodes of the biconnected component of the edge (Colombo et al. 2012). For each size, it makes the subsets as one index array and tests them in batches. It stops at the first separating set.
- **Two modes.** The default is the textbook algorithm above. With `tetrad_compat=True`, the search copies Tetrad 7.6.5 `Fci` and gives the same PAG as ETIA on continuous and mixed data. The README lists the Tetrad defects that this mode copies.

## References

- Spirtes, P., Meek, C. and Richardson, T. (1995). Causal inference in the presence of latent variables and selection bias. In *Proceedings of the 11th Conference on Uncertainty in Artificial Intelligence (UAI)*, 499–506. [arXiv:1302.4983](https://arxiv.org/abs/1302.4983)
- Spirtes, P., Glymour, C. and Scheines, R. (2000). *Causation, Prediction, and Search*, 2nd edition. MIT Press.
- Zhang, J. (2008a). On the completeness of orientation rules for causal discovery in the presence of latent confounders and selection bias. *Artificial Intelligence* 172(16–17): 1873–1896. [doi:10.1016/j.artint.2008.08.001](https://doi.org/10.1016/j.artint.2008.08.001)
- Colombo, D., Maathuis, M. H., Kalisch, M. and Richardson, T. S. (2012). Learning high-dimensional directed acyclic graphs with latent and selection variables. *Annals of Statistics* 40(1): 294–321. [doi:10.1214/11-AOS940](https://doi.org/10.1214/11-AOS940)

**Not verified.** The numbering of the rules (R0 to R10) follows Zhang (2008a), but I did not read the full text of the paper. The search found only the abstract and secondary sources.

## See also

[[PAG]] · [[MAG]] · [[Zhang-Orientation-Rules]] · [[RFCI]] · [[GFCI]] · [[PC]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
