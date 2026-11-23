<!-- meta
title: CFCI
kind: algorithm
jax: done (increment 4, `etia_jax.search.fci.cfci`)
text: draft
-->

<sub>Tags: algorithm · [Constraint-based search](Family-Constraint-Based) · ETIA-JAX: done (increment 4) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

Conservative FCI: the conservative collider rule of CPC in FCI.

## Assumptions

- The same as [[FCI]], and adjacency-faithfulness in place of full faithfulness for the collider decisions.

## Description

CFCI is FCI with the collider step of [[CPC]]. For each unshielded triple $\langle X, Y, Z \rangle$, it checks all separating sets of X and Z among the adjacent nodes of X and of Z:

- Y in none of the sets: orient $X \ast\!\!\to Y \leftarrow\!\!\ast\, Z$,
- Y in all of the sets: a definite non-collider,
- otherwise: an ambiguous triple.

The orientation rules use only the unambiguous triples. Colombo and Maathuis combine the order-independent skeleton with this rule in **CFCI-stable**, and with the majority rule in MFCI-stable (Colombo and Maathuis 2014, Section 4.4).

## Pseudo-code

```text
Input:  variables V, CI test ci, level alpha
Output: PAG with ambiguous triples marked

1  (G, sep) <- FAS(V, ci, alpha)
2  classify each unshielded triple with the CPC rule (collider, non-collider, ambiguous)
3  Possible-D-SEP step of FCI;  classify the triples again with the CPC rule
4  apply R1 to R10, without the ambiguous triples
5  return G
```

## Properties

- CFCI is more cautious than FCI: it leaves more circles, but it makes fewer wrong arrowheads when orientation-faithfulness fails.
- The oracle versions of the order-independent FCI variants are sound and complete (Colombo and Maathuis 2014, Section 4.4).

## In ETIA-JAX

**Status:** done (increment 4). Code: `etia_jax.search.fci.cfci`.

- **Call.** `etia_jax.search.fci.cfci(ci, alpha=0.05)`.
- **Two modes.** The default uses the conservative rule of CPC in FCI. With `tetrad_compat=True`, the search copies Tetrad 7.6.5 `Cfci`.
- **Tetrad defects (kept only in `tetrad_compat` mode).** CFCI keeps its own map of separating sets, which is empty at the first R0. Its possible-m-sep step tests only the side of X (README, increment 4).

## References

- Ramsey, J., Zhang, J. and Spirtes, P. (2006). Adjacency-faithfulness and conservative causal inference. In *Proceedings of the 22nd Conference on Uncertainty in Artificial Intelligence (UAI)*, 401–408. [arXiv:1206.6843](https://arxiv.org/abs/1206.6843)
- Colombo, D. and Maathuis, M. H. (2014). Order-independent constraint-based causal structure learning. *Journal of Machine Learning Research* 15: 3921–3962. [JMLR](https://jmlr.org/papers/v15/colombo14a.html)

## See also

[[FCI]] · [[CPC]] · [[RFCI]] · [[FCI-Max]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
