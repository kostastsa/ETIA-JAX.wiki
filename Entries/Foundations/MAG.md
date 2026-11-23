<!-- meta
title: MAG
kind: concept
group: Equivalence classes
text: draft
-->

<sub>Tags: concept · [Foundations](Foundations) · Equivalence classes · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

A maximal ancestral graph: the marginal of a DAG over the observed variables when latent and selection variables can exist.

## Description

A **mixed graph** has directed edges ($\to$) and bidirected edges ($\leftrightarrow$). (With selection variables, it also has undirected edges. This entry omits that case.) A mixed graph is a **maximal ancestral graph** (MAG) if (Zhang 2008b, Definition 1, pp. 1441–1442):

1. **Ancestral.** It has no directed cycle and no almost directed cycle. An almost directed cycle is a bidirected edge $X \leftrightarrow Y$ where X is an ancestor of Y.
2. **Maximal.** No inducing path connects two non-adjacent nodes. Thus each missing edge corresponds to a conditional independence.

**Meaning of the edges.** In the MAG of a causal DAG with latent variables:

- $X \to Y$: X is an ancestor of Y, and Y is not an ancestor of X.
- $X \leftrightarrow Y$: neither is an ancestor of the other. Typically a latent common cause connects them.

**From a DAG to its MAG.** Let $G$ be a DAG over observed variables $O$ and latent variables $L$.

1. X and Y in $O$ are adjacent if and only if $G$ has an inducing path between them relative to $L$. (Equivalently, no subset of $O \setminus \{X, Y\}$ d-separates them.)
2. The mark at Y is an arrowhead if Y is not an ancestor of X in $G$. Otherwise it is a tail.

[[m-separation|d-separation]] in the MAG gives exactly the d-separations of $G$ among the observed variables.

## Properties

- **Closed under marginalization and conditioning.** The class of MAG models contains all DAG models. The marginal of a MAG model is again a MAG model (Richardson and Spirtes 2002, p. 962). A DAG over the observed variables does not have this property.
- **Equivalence.** Several MAGs can imply the same m-separations. A [[PAG]] represents their class.
- **Causal reading.** A directed edge in a MAG does not always mean a direct cause. It means "ancestor". A *visible* directed edge excludes a latent confounder (Zhang 2008b, Definition 8, p. 1448).

ETIA-JAX has code for this concept: `etia_jax.graphs.convert.dag_to_mag` (with `has_inducing_path`). On 60 random graphs, its MAGs are the same as those of Tetrad (README, increment 1).

## References

- Richardson, T. and Spirtes, P. (2002). Ancestral graph Markov models. *Annals of Statistics* 30(4): 962–1030. [doi:10.1214/aos/1031689015](https://doi.org/10.1214/aos/1031689015)
- Zhang, J. (2008b). Causal reasoning with ancestral graphs. *Journal of Machine Learning Research* 9: 1437–1474. [JMLR](https://jmlr.org/papers/v9/zhang08a.html)

## See also

[[PAG]] · [[d-separation]] · [[Causal-Sufficiency]] · [[FCI]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
