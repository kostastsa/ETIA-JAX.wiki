<!-- meta
title: PC
kind: algorithm
jax: done (increment 3, `etia_jax.search.pc`)
text: draft
-->

<sub>Tags: algorithm · [Constraint-based search](Family-Constraint-Based) · ETIA-JAX: done (increment 3) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

Find the skeleton with CI tests, orient the unshielded colliders, then apply the Meek rules. The output is a CPDAG.

## Assumptions

- [[Causal-Sufficiency]]: no latent common causes and no selection bias.
- The [[Causal-Markov-Condition]] and [[Faithfulness]].
- The CI test gives correct decisions. With finite data, this is true only approximately.

Under these assumptions, PC finds the [[CPDAG]] of the correct DAG (Spirtes, Glymour and Scheines 2000).

## Description

PC has three steps.

1. **Skeleton ([[FAS]]).** Start from the complete undirected graph. For each depth $d = 0, 1, 2, \dots$, test each adjacent pair X, Y. Use each subset S of size d of the adjacent nodes of X (or of Y), without the other node. When the test accepts $X \perp Y \mid S$, remove the edge and keep S as the separating set $\mathrm{sep}(X, Y)$. Stop when no node has more than d other adjacent nodes.
2. **Colliders.** For each unshielded triple X - Y - W (X and W not adjacent), orient $X \to Y \leftarrow W$ when Y is not in $\mathrm{sep}(X, W)$.
3. **Propagation.** Apply the [[Meek-Rules]] until no rule changes the graph.

The search uses only the adjacent nodes as candidate separating sets. Thus the number of tests depends on the maximum degree of the graph and not on the number of variables. This makes PC fast on sparse graphs (Spirtes and Glymour 1991).

**Order dependence.** In the first form of the algorithm, the result of step 1 can change with the sequence of the variables. A removal changes the adjacent sets of the next pairs at the same depth. PC-stable keeps the adjacent sets fixed during a depth (Colombo and Maathuis 2014). Thus the skeleton is the same for each sequence of the variables.

## Pseudo-code

```text
Input:  variables V, CI test ci, level alpha
Output: CPDAG G

# Step 1: skeleton (PC-stable)
1   G <- complete undirected graph on V
2   d <- 0
3   repeat
4       a(X) <- adj(G, X) for each X               # fixed for this depth (stable)
5       for each pair X - Y in G:
6           for each S in subsets of a(X) \ {Y} with |S| = d:
7               if ci(X, Y, S) gives p > alpha:
8                   remove X - Y;  sep(X, Y) <- S;  break
9       d <- d + 1
10  until |a(X) \ {Y}| < d for all adjacent X, Y

# Step 2: colliders
11  for each triple X - Y - W with X, W not adjacent:
12      if Y not in sep(X, W):  orient X -> Y <- W

# Step 3: Meek rules R1 to R3 (R4 only with background knowledge)
13  repeat apply R1, R2, R3 until no change
14  return G
```

## Properties

- **Correctness.** With a CI oracle, PC finds the correct CPDAG (Spirtes, Glymour and Scheines 2000).
- **Consistency.** For Gaussian data and sparse graphs, PC with the [[FisherZ]] test is uniformly consistent, also when the number of variables grows with n (Kalisch and Bühlmann 2007).
- **Cost.** In the worst condition, the number of tests is exponential in the maximum degree. For sparse graphs, the cost is polynomial.
- **Conflicts.** With finite data, two collider orientations can disagree on one edge. Then the result changes with the sequence of the orientations. [[CPC]] marks such triples as ambiguous.

## Variants

- **PC-stable** (Colombo and Maathuis 2014): the default of ETIA-JAX.
- [[CPC]]: conservative orientation of the colliders.
- [[FCI]]: the same skeleton step, but with latent variables and a PAG as output.

## In ETIA-JAX

**Status:** done (increment 3). Code: `etia_jax.search.pc`.

- **Call.** `pc(FisherZ(X), alpha=0.05)` returns the mark matrix of the CPDAG, the skeleton with the separating sets, and the number of CI queries.
- **Batched depths.** At the start of each depth, the search finds all possible queries of that depth. It sends them to the CI test in one batch. Then it replays the sequential logic from a cache.
- **Two modes.** The default is PC-stable with the textbook rules. With `tetrad_compat=True`, the search gives the same graph as ETIA (Tetrad 7.6.5) on all 116 fixture searches. The README lists the Tetrad defects that this mode copies.
- **Knowledge.** `knowledge=` accepts tiers and forbidden edges ([[Background-Knowledge]]).

## References

- Spirtes, P. and Glymour, C. (1991). An algorithm for fast recovery of sparse causal graphs. *Social Science Computer Review* 9(1): 62–72. [doi:10.1177/089443939100900106](https://doi.org/10.1177/089443939100900106)
- Spirtes, P., Glymour, C. and Scheines, R. (2000). *Causation, Prediction, and Search*, 2nd edition. MIT Press. Section 5.4.2.
- Meek, C. (1995). Causal inference and causal explanation with background knowledge. In *Proceedings of the 11th Conference on Uncertainty in Artificial Intelligence (UAI)*, 403–410. [arXiv:1302.4972](https://arxiv.org/abs/1302.4972)
- Kalisch, M. and Bühlmann, P. (2007). Estimating high-dimensional directed acyclic graphs with the PC-algorithm. *Journal of Machine Learning Research* 8: 613–636. [JMLR](https://jmlr.org/papers/v8/kalisch07a.html)
- Colombo, D. and Maathuis, M. H. (2014). Order-independent constraint-based causal structure learning. *Journal of Machine Learning Research* 15: 3921–3962. [JMLR](https://jmlr.org/papers/v15/colombo14a.html)

**Not verified.** The section number 5.4.2 comes from a table of contents. It is possible that it does not apply to the 2nd edition.

## See also

[[FAS]] · [[CPC]] · [[FCI]] · [[GFCI]] · [[PCMCI]] · [[Meek-Rules]] · [[CPDAG]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
