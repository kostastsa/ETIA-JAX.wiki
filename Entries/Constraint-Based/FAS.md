<!-- meta
title: Fast adjacency search
kind: procedure
jax: done (increment 3, `etia_jax.search.pcalg.fas`)
text: draft
-->

<sub>Tags: procedure · [Constraint-based search](Family-Constraint-Based) · ETIA-JAX: done (increment 3) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

The skeleton step of PC. It removes the edge X - Y when a CI test accepts that X and Y are independent given some adjacent nodes.

## Assumptions

- [[Adjacency-faithfulness|Faithfulness]]: adjacent nodes are dependent given each set of other nodes (Ramsey et al. 2006).
- A correct CI test (or, with finite data, a test with good size and power).

## Description

The **fast adjacency search** (FAS) starts from the complete undirected graph. It removes edges in levels $\ell = 0, 1, 2, \dots$. At level $\ell$, it takes each adjacent pair X, Y. It tests $X \perp Y \mid S$ for each set S of $\ell$ adjacent nodes of X (without Y). When a test accepts independence, it removes the edge and stores S as the separating set $\mathrm{sep}(X, Y)$. It stops when no node has more than $\ell$ other adjacent nodes (Spirtes et al. 2000, Section 5.4.2, p. 84).

Only adjacent nodes are candidates. In a DAG, two nodes that are not adjacent are separated by the parents of one of them. These parents stay adjacent during the search. Thus the search does not need all subsets of $V$.

**Order dependence and PC-stable.** In the original FAS, a removal at level $\ell$ changes the adjacent sets of the next pairs at the same level. The skeleton thus depends on the order of the variables. PC-stable stores the adjacent sets $a(X)$ at the start of each level and uses them for the whole level (Colombo and Maathuis 2014, Algorithm 4.1). Then the skeleton is order-independent (Colombo and Maathuis 2014, Theorem 2).

## Pseudo-code

```text
Input:  variables V, CI test ci, level alpha, max depth
Output: skeleton G, separating sets sep

1   G <- complete undirected graph on V;  l <- -1
2   repeat
3       l <- l + 1
4       for each X:  a(X) <- adj(G, X)                 # PC-stable: fixed for this level
5       for each pair X - Y still in G, with |a(X) \ {Y}| >= l:
6           for each S subset of a(X) \ {Y} with |S| = l:
7               if ci(X, Y, S) gives p > alpha:
8                   remove X - Y;  sep(X, Y) <- S;  break
9   until |a(X) \ {Y}| < l for each adjacent pair, or l = max depth
10  return G, sep
```

## Properties

- **Correct with an oracle.** With a d-separation oracle, FAS gives the skeleton of the correct DAG (Spirtes et al. 2000).
- **Cost.** The number of tests is bounded by a polynomial in the number of variables for a fixed maximum degree. The worst case is exponential in the maximum degree.
- **High dimensions.** Take sparse Gaussian DAGs and partial correlation tests. The skeleton of PC is consistent, also when the number of variables grows with n (Kalisch and Bühlmann 2007).

## In ETIA-JAX

**Status:** done (increment 3). Code: `etia_jax.search.pcalg.fas`.

- **Call.** `etia_jax.search.pcalg.fas(cache, p, depth, mode="stable", knowledge=None)`. The CI cache `CICache` stores each answer.
- **Batched levels.** At the start of each level, FAS finds all possible queries of the level. It sends them to the CI test in one batch. Then it replays the sequential logic from the cache. The result is the same as with one query at a time (README, increment 3).
- **Tetrad mode.** Tetrad 7.6.5 asks for `stable=True`, but its "stable" FAS changes the copy of the adjacencies during a level. Thus it is not order-independent. `mode="sequential"` copies this behavior for `tetrad_compat=True` (README, increment 3).
- **Knowledge.** With tiers, the conditioning sets of side X use only the possible parents of X, as Tetrad does.

## References

- Spirtes, P., Glymour, C. and Scheines, R. (2000). *Causation, Prediction, and Search*, 2nd edition. MIT Press.
- Colombo, D. and Maathuis, M. H. (2014). Order-independent constraint-based causal structure learning. *Journal of Machine Learning Research* 15: 3921–3962. [JMLR](https://jmlr.org/papers/v15/colombo14a.html)
- Ramsey, J., Zhang, J. and Spirtes, P. (2006). Adjacency-faithfulness and conservative causal inference. In *Proceedings of the 22nd Conference on Uncertainty in Artificial Intelligence (UAI)*, 401–408. [arXiv:1206.6843](https://arxiv.org/abs/1206.6843)
- Kalisch, M. and Bühlmann, P. (2007). Estimating high-dimensional directed acyclic graphs with the PC-algorithm. *Journal of Machine Learning Research* 8: 613–636. [JMLR](https://jmlr.org/papers/v8/kalisch07a.html)

## See also

[[PC]] · [[CPC]] · [[FCI]] · [[d-separation]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
