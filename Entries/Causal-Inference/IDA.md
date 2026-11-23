<!-- meta
title: IDA
kind: algorithm
jax: no
text: draft
-->

<sub>Tags: algorithm · [Causal inference](Family-Causal-Inference) · ETIA-JAX: no · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

Intervention calculus when the DAG is absent: a set of possible effects, one for each DAG in the CPDAG.

## Assumptions

- A linear Gaussian SEM without latent variables, and a distribution faithful to the DAG.

## Description

With observational data, a search finds a [[CPDAG]], not one DAG. The causal effect of $X_i$ on Y can be different in different DAGs of the class. IDA estimates all possible effects (Maathuis et al. 2009):

1. Estimate the CPDAG with [[PC]].
2. Take each DAG in the class. The effect of $X_i$ on Y is then the coefficient of $X_i$ in the regression of Y on $X_i$ and its parents.
3. The result is a **multiset** $\Theta_i$ of possible effects.

**Local version.** Listing all DAGs is expensive. The local algorithm uses only the neighborhood of $X_i$ in the CPDAG. It takes each set of possible parents of $X_i$ that creates no new unshielded collider. It gives the same set of values, with possibly different multiplicities (Maathuis et al. 2009, abstract and Section 3).

**Summary of the effects.** The minimum absolute value $\min_j |\theta_{ij}|$ is a lower bound on the size of the effect of $X_i$ on Y. IDA uses it to rank the variables by causal importance (Maathuis et al. 2009, p. 3135).

## Pseudo-code

```text
Input:  data, target Y, alpha
Output: multiset of possible effects for each X_i

1  C <- PC(data, alpha)
2  for each X_i:
3      for each set S of neighbors of X_i in C (undirected edges) such that orienting S -> X_i
4          and X_i -> (other neighbors) creates no new unshielded collider:
5          theta <- coefficient of X_i in the regression of Y on X_i + parents(X_i) + S
6          add theta to Theta_i
7  return Theta_i for each i (and min |theta| as a lower bound)
```

## Properties

- **Consistency.** IDA is consistent in sparse high-dimensional settings, because PC is (Maathuis et al. 2009).
- The local version scales to thousands of variables.

## In ETIA-JAX

**Status:** not in ETIA-JAX and not planned. ETIA does not have this item.

## References

- Maathuis, M. H., Kalisch, M. and Bühlmann, P. (2009). Estimating high-dimensional intervention effects from observational data. *Annals of Statistics* 37(6A): 3133–3164. [doi:10.1214/09-AOS685](https://doi.org/10.1214/09-AOS685)

## See also

[[Adjustment-Sets]] · [[PC]] · [[CPDAG]] · [[Do-Calculus]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
