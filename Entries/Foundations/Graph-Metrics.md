<!-- meta
title: Graph metrics
kind: procedure
jax: done (increment 1, `etia_jax.graphs.metrics`)
text: draft
-->

<sub>Tags: procedure · [Foundations](Foundations) · ETIA-JAX: done (increment 1) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

Measures of the difference between an estimated graph and the correct graph, for example the structural Hamming distance.

## Description

A simulation study compares the graph that a search finds with the correct graph. The common measures are:

- **Structural Hamming distance (SHD).** The number of operations that make the two graphs equal: add or delete an undirected edge, and add, remove or reverse the orientation of an edge. Tsamardinos et al. define the SHD on PDAGs, not on DAGs, so that a search gets no penalty for differences that the data cannot resolve (Tsamardinos et al. 2006, p. 52).
- **Adjacency precision and recall.** Precision is the fraction of the estimated adjacencies that are in the correct skeleton. Recall is the fraction of the correct adjacencies that the search finds. F1 is their harmonic mean.
- **Arrowhead (orientation) precision and recall.** The same quantities for the arrowhead marks, often only on the correct adjacencies.
- **AUROC of edge weights.** For searches that give weights (for example [[SAM]] or [[NOTEARS]]), the area under the ROC curve of the weights against the correct edges.

## Pseudo-code

```text
Input:  mark matrices T (correct) and E (estimated), size p x p
Output: SHD

1  shd <- 0
2  for each pair i < j:
3      if T[i, j] != E[i, j] or T[j, i] != E[j, i]:  shd <- shd + 1
4  return shd
```

## Properties

- The SHD gives the same penalty to each error. Thus a missing edge and a reversed edge count the same (Tsamardinos et al. 2006, p. 53).
- The SHD of the pseudo-code above counts each node pair once. It counts a reversed edge as one error.
- Compare an estimated graph with the correct graph of the same type: a CPDAG with the CPDAG of the correct DAG, a PAG with the PAG of the correct MAG.

## In ETIA-JAX

**Status:** done (increment 1). Code: `etia_jax.graphs.metrics`.

- **Calls.** `etia_jax.graphs.metrics.shd(G_true, G_est)` (one error for each node pair whose edge or marks differ) and `adjacency_scores(G_true, G_est)` (precision, recall, F1).
- **Used by.** The demos and the tests of the searches. The tests of [[SAM]] use the AUROC (README, increment 7).

## References

- Tsamardinos, I., Brown, L. E. and Aliferis, C. F. (2006). The max-min hill-climbing Bayesian network structure learning algorithm. *Machine Learning* 65(1): 31–78. [doi:10.1007/s10994-006-6889-7](https://doi.org/10.1007/s10994-006-6889-7)

## See also

[[Graph-Encoding]] · [[CPDAG]] · [[PAG]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
