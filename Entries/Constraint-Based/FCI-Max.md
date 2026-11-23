<!-- meta
title: FCI-Max
kind: algorithm
jax: done (increment 4, `etia_jax.search.fci.fcimax`)
text: draft
-->

<sub>Tags: algorithm · [Constraint-based search](Family-Constraint-Based) · ETIA-JAX: done (increment 4) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

FCI with the Max-P rule for the colliders.

## Assumptions

- The same as [[FCI]]: no [[Causal-Sufficiency]] needed.

## Description

The Max-P idea comes from PC-Max (Ramsey 2016). When several sets separate X and Z, the most reliable one is the set with the **highest p-value**. Take an unshielded triple $\langle X, Y, Z \rangle$. PC-Max searches the subsets of the adjacent nodes of X and of Z. It takes the separating set with the highest p-value. It orients a collider when Y is not in that set. Unlike [[CPC]], which uses a vote over the sets, Max-P gives a decision for every triple, so no triple stays ambiguous (Ramsey 2016, p. 1). PC-Max also avoids bidirected edges in the orientation of colliders.

FCI-Max applies the same rule to the collider steps of [[FCI]]. The other steps (skeleton, Possible-D-SEP, orientation rules) are those of FCI.

## Pseudo-code

```text
Input:  skeleton G from FAS, CI test ci, level alpha
Output: colliders for the next FCI steps

1  for each unshielded triple X - Y - Z in G:
2      S* <- the set S among subsets of adj(X) or adj(Z) with the largest p-value of ci(X, Z, S)
3      if Y not in S*:  orient X *-> Y <-* Z
4  continue with Possible-D-SEP and the orientation rules of FCI
```

## Properties

- Max-P uses more tests than PC, but fewer orientation conflicts arise in finite samples (Ramsey 2016).
- The decision is not conservative: a wrong separating set with a high p-value gives a wrong orientation.

## In ETIA-JAX

**Status:** done (increment 4). Code: `etia_jax.search.fci.fcimax`.

- **Call.** `etia_jax.search.fci.fcimax(ci, alpha=0.05)`.
- **Two modes.** The default is FCI with the Max-P collider step. With `tetrad_compat=True`, the search copies Tetrad 7.6.5 `FciMax` with the defaults of ETIA. In Tetrad, FCI-Max gives an empty knowledge to its final orientation (README, increments 4 and 6).

## References

- Ramsey, J. (2016). Improving accuracy and scalability of the PC algorithm by maximizing p-value. arXiv preprint. [arXiv:1610.00378](https://arxiv.org/abs/1610.00378)
- Spirtes, P., Meek, C. and Richardson, T. (1995). Causal inference in the presence of latent variables and selection bias. In *Proceedings of the 11th Conference on Uncertainty in Artificial Intelligence (UAI)*, 499–506. [arXiv:1302.4983](https://arxiv.org/abs/1302.4983)

**Not verified.** The corpus has no paper on FCI-Max itself. The description of the collider step follows Ramsey (2016), which defines Max-P for PC, and the ETIA-JAX code.

## See also

[[FCI]] · [[CPC]] · [[PC]] · [[CFCI]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
