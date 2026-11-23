<!-- meta
title: PAG
kind: concept
group: Equivalence classes
text: draft
-->

<sub>Tags: concept · [Foundations](Foundations) · Equivalence classes · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

The graph that represents a Markov equivalence class of MAGs. A circle mark means that the class contains both marks.

## Description

Let $[M]$ be the [[Markov-Equivalence]] class of a [[MAG]] $M$. The **partial ancestral graph** (PAG) of $[M]$ is a partial mixed graph such that (Zhang 2008b, Definition 3, p. 1444):

1. it has the same adjacencies as $M$ (and as each member of $[M]$),
2. a mark is an arrowhead if and only if all MAGs in $[M]$ have an arrowhead there,
3. a mark is a tail if and only if all MAGs in $[M]$ have a tail there.

All other marks are circles. A PAG thus plays the role of the [[CPDAG]] for the case with latent variables.

**Reading the edges.**

| Edge | Meaning in every MAG of the class |
|---|---|
| X → Y | X is an ancestor of Y, Y is not an ancestor of X |
| X ↔ Y | neither is an ancestor of the other |
| X o→ Y | Y is not an ancestor of X |
| X o–o Y | no mark is fixed |

A path is *possibly directed* from X to Y when no edge on it is into the earlier node. X is then a *possible ancestor* of Y (Zhang 2008b, p. 1445).

## Properties

- **Testable.** Different PAGs imply different sets of conditional independences. Thus a PAG is in principle testable from the observed independences (Zhang 2008b, p. 1445).
- **Learnable.** [[FCI]] with the complete [[Zhang-Orientation-Rules]] finds the PAG from a correct CI oracle (Zhang 2008a).
- **Causal reasoning.** Zhang gives rules to compute some effects of interventions directly from a PAG (Zhang 2008b, Sections 4 and 5).

ETIA-JAX has code for this concept: `etia_jax.graphs.convert.mag_to_pag` and `dag_to_pag`. On 13 of 60 fixture graphs, the PAGs of ETIA-JAX differ from those of Tetrad `DagToPag`. An exhaustive search over the MAGs shows that the ETIA-JAX PAGs are correct (README, "Known differences from Tetrad").

## References

- Zhang, J. (2008b). Causal reasoning with ancestral graphs. *Journal of Machine Learning Research* 9: 1437–1474. [JMLR](https://jmlr.org/papers/v9/zhang08a.html)
- Zhang, J. (2008a). On the completeness of orientation rules for causal discovery in the presence of latent confounders and selection bias. *Artificial Intelligence* 172(16–17): 1873–1896. [doi:10.1016/j.artint.2008.08.001](https://doi.org/10.1016/j.artint.2008.08.001)
- Spirtes, P., Meek, C. and Richardson, T. (1995). Causal inference in the presence of latent variables and selection bias. In *Proceedings of the 11th Conference on Uncertainty in Artificial Intelligence (UAI)*, 499–506. [arXiv:1302.4983](https://arxiv.org/abs/1302.4983)

## See also

[[MAG]] · [[FCI]] · [[Zhang-Orientation-Rules]] · [[Graph-Encoding]] · [[CPDAG]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
