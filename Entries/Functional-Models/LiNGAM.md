<!-- meta
title: LiNGAM
kind: algorithm
jax: no
text: draft
-->

<sub>Tags: algorithm · [Functional causal models](Family-Functional-Models) · ETIA-JAX: no · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

Linear non-Gaussian acyclic models: independent component analysis finds a unique DAG.

## Assumptions

- A linear SEM $x = Bx + e$ with an acyclic $B$.
- Mutually independent noise terms, all non-Gaussian (or all but one).
- [[Causal-Sufficiency]].

## Description

With Gaussian noise, the data identify the DAG only up to its [[Markov-Equivalence]] class. With non-Gaussian noise, the full DAG and all its parameters are identifiable (Shimizu et al. 2006, p. 2004).

The model $x = Bx + e$ gives $x = A e$ with $A = (I - B)^{-1}$. This is the model of **independent component analysis** (ICA): the observed data are a linear mixture of non-Gaussian independent components. ICA estimates the unmixing matrix $W = A^{-1}$ up to the order and the scale of its rows. **ICA-LiNGAM** then finds the row permutation that gives no zeros on the diagonal, and normalizes the rows. Last, it finds the causal order that makes $B = I - W$ as close as possible to lower triangular (Shimizu et al. 2006, Section 4).

## Pseudo-code

```text
Input:  data X (d variables), threshold
Output: B (weighted DAG)

1  W <- ICA unmixing matrix of X                      # e.g. FastICA
2  permute the rows of W so that the diagonal has no small entries
3  divide each row by its diagonal entry;  B <- I - W
4  find the variable order that makes B closest to strictly lower triangular
5  set small entries of B to 0 (pruning) and return B
```

## Properties

- **Identifiability.** The causal order and the coefficients are identifiable from observational data under the assumptions above (Shimizu et al. 2006).
- ICA is an iterative method that can converge to a local optimum, and the result depends on the scale of the variables. [[DirectLiNGAM]] avoids ICA.

## In ETIA-JAX

**Status:** not in ETIA-JAX and not planned. ETIA does not have this item.

## References

- Shimizu, S., Hoyer, P. O., Hyvärinen, A. and Kerminen, A. (2006). A linear non-Gaussian acyclic model for causal discovery. *Journal of Machine Learning Research* 7: 2003–2030. [JMLR](https://jmlr.org/papers/v7/shimizu06a.html)

## See also

[[DirectLiNGAM]] · [[ANM]] · [[Structural-Causal-Model]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
