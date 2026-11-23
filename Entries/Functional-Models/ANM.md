<!-- meta
title: Additive noise model
kind: algorithm
jax: no
text: draft
-->

<sub>Tags: algorithm · [Functional causal models](Family-Functional-Models) · ETIA-JAX: no · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

Orient X - Y as X -> Y when the residual of a nonlinear regression of Y on X is independent of X.

## Assumptions

- An additive noise model: $y = f(x) + n$ with $n$ independent of $x$.
- Causal sufficiency.

## Description

For two variables, the **additive noise model** (ANM) $y = f(x) + n$, $n \perp x$, is in general not reversible: no model $x = g(y) + \tilde n$ with $\tilde n \perp y$ gives the same joint distribution. The exceptions satisfy a specific differential equation, for example the linear Gaussian case (Hoyer et al. 2008, Theorem 1). Thus the direction of a causal link is identifiable for "almost any" nonlinearity.

**Test for two variables.** Fit a nonlinear regression of y on x, compute the residuals $\hat n = y - \hat f(x)$, and test whether $\hat n$ is independent of x (for example with an HSIC test). Do the same in the other direction. Accept the direction whose residuals are independent (Hoyer et al. 2008, Section 4).

**Many variables.** Peters et al. extend the identifiability to DAGs with more variables: under mild conditions, a continuous ANM over d variables identifies the full DAG (Peters et al. 2014).

## Pseudo-code

```text
Input:  samples of x and y, regression method, independence test
Output: x -> y, y -> x, or undecided

1  r_y <- y - regression of y on x;  p_xy <- independence test p-value(r_y, x)
2  r_x <- x - regression of x on y;  p_yx <- independence test p-value(r_x, y)
3  if p_xy > alpha and p_yx <= alpha: return x -> y
4  if p_yx > alpha and p_xy <= alpha: return y -> x
5  return undecided
```

## Properties

- The ANM can orient edges that a CPDAG leaves undirected.
- The decision depends on the regression method and on the power of the independence test.

## In ETIA-JAX

**Status:** not in ETIA-JAX and not planned. ETIA does not have this item.

## References

- Hoyer, P. O., Janzing, D., Mooij, J. M., Peters, J. and Schölkopf, B. (2008). Nonlinear causal discovery with additive noise models. In *Advances in Neural Information Processing Systems 21 (NIPS)*, 689–696.
- Peters, J., Mooij, J. M., Janzing, D. and Schölkopf, B. (2014). Causal discovery with continuous additive noise models. *Journal of Machine Learning Research* 15: 2009–2053. [JMLR](https://jmlr.org/papers/v15/peters14a.html)

**Not verified.** The page numbers 689–696 of Hoyer et al. (2008) come from memory. The corpus copy has no page numbers.

## See also

[[LiNGAM]] · [[SAM]] · [[KCI]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
