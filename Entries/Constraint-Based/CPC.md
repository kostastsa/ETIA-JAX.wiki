<!-- meta
title: CPC
kind: algorithm
jax: done (increment 3, `etia_jax.search.cpc`)
text: draft
-->

<sub>Tags: algorithm · [Constraint-based search](Family-Constraint-Based) · ETIA-JAX: done (increment 3) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

Conservative PC: orient a collider only when all the separating sets agree.

## Assumptions

- The [[Causal-Markov-Condition]], [[Causal-Sufficiency]] and adjacency-faithfulness. CPC does not need orientation-faithfulness (Ramsey et al. 2006).

## Description

PC decides each unshielded collider from one separating set: the first set that the skeleton step found. With finite data, or when orientation-faithfulness fails, another separating set can give the opposite decision. CPC replaces the collider step of PC with a check of all candidate sets (Ramsey et al. 2006, Section 3, step S3'):

For each unshielded triple $\langle A, B, C \rangle$, check all subsets of the adjacent nodes of A and of the adjacent nodes of C:

- if B is in **none** of the sets that separate A and C, orient $A \to B \leftarrow C$,
- if B is in **all** of these sets, mark the triple as a non-collider,
- otherwise, mark the triple as **ambiguous**.

The orientation rules then use only the unambiguous triples.

**Majority rule.** CPC can leave many triples ambiguous. The majority rule PC (MPC) orients a collider when B is in less than half of the separating sets (Colombo and Maathuis 2014, Section 4.2).

## Pseudo-code

```text
Input:  skeleton G and CI test ci from FAS, level alpha
Output: CPDAG (with ambiguous triples marked)

1  for each unshielded triple A - B - C in G:
2      S <- all subsets S of adj(A) or of adj(C) with ci(A, C, S) giving p > alpha
3      if no set in S contains B:      orient A -> B <- C
4      else if all sets in S contain B: mark (A, B, C) as a non-collider
5      else:                           mark (A, B, C) as ambiguous
6  apply the Meek rules, but do not use ambiguous triples
7  return G and the list of ambiguous triples
```

## Properties

- **Correct under weaker assumptions.** Under the causal Markov condition and adjacency-faithfulness, CPC is asymptotically correct: if orientation-faithfulness fails, its output marks the problem instead of a wrong orientation (Ramsey et al. 2006, Section 3).
- **Speed.** CPC runs almost as fast as PC, because the extra tests use only the sets of the adjacent nodes (Ramsey et al. 2006, p. 401).
- **Order independence.** CPC-stable (FAS-stable with the CPC collider step) is order-independent for the skeleton and the colliders (Colombo and Maathuis 2014, Theorem 4).

## In ETIA-JAX

**Status:** done (increment 3). Code: `etia_jax.search.cpc`.

- **Call.** `etia_jax.search.cpc(ci, alpha=0.05)` returns the graph and the lists `colliders`, `noncolliders` and `ambiguous`.
- **Tetrad mode.** Tetrad 7.6.5 looks for separating sets in adj(A) or adj(C) only when that set has two or more nodes. Thus a collider whose ends have only B as adjacent node stays ambiguous. The default of ETIA-JAX uses each side that has one or more nodes (README, increment 3).
- **Agreement with ETIA.** With `tetrad_compat=True`, CPC gives the same graph as ETIA on all 116 fixture searches. On 100 variables, CPC of ETIA-JAX is 6.1 times faster than ETIA (README, increments 3 and docs).

## References

- Ramsey, J., Zhang, J. and Spirtes, P. (2006). Adjacency-faithfulness and conservative causal inference. In *Proceedings of the 22nd Conference on Uncertainty in Artificial Intelligence (UAI)*, 401–408. [arXiv:1206.6843](https://arxiv.org/abs/1206.6843)
- Colombo, D. and Maathuis, M. H. (2014). Order-independent constraint-based causal structure learning. *Journal of Machine Learning Research* 15: 3921–3962. [JMLR](https://jmlr.org/papers/v15/colombo14a.html)

## See also

[[PC]] · [[CFCI]] · [[FCI-Max]] · [[Faithfulness]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
