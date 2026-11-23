<!-- meta
title: Bootstrap edge confidence
kind: procedure
jax: planned (increment 10)
text: draft
-->

<sub>Tags: procedure · [Causal inference](Family-Causal-Inference) · ETIA-JAX: planned (increment 10) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

The frequency of each edge and mark over bootstrap samples, as a confidence measure.

## Description

A causal graph from finite data is uncertain. ETIA measures this uncertainty with the bootstrap (Biza et al. 2025, p. 72):

1. Draw B bootstrap samples of the rows.
2. Apply the selected causal configuration to each sample. This gives a population of graphs.
3. For each causal finding of the selected graph $\hat G$, compute:
   - the **edge discovery frequency**: the fraction of the graphs that contain exactly this edge (for example $A \to B$),
   - the **edge consistency frequency**: the fraction of the graphs that contain the edge in any form that is consistent with it. For example, $A \to B$ and $A \circ\!\!\to B$ are consistent, because both can be true in the same PAG.

The same measures extend to paths: the path discovery frequency and the path consistency frequency.

**Interpretation.** The frequencies show the uncertainty of a finding that comes from the finite sample. They are not the probability that the finding is true, independently of the algorithm (Biza et al. 2025, p. 72).

## Pseudo-code

```text
Input:  data D, configuration a, selected graph G_hat, number of samples B
Output: discovery and consistency frequency for each edge of G_hat

1  for b = 1..B:
2      D_b <- B rows drawn from D with replacement
3      G_b <- a(D_b)
4  for each edge e of G_hat:
5      disc(e) <- fraction of b with the same edge in G_b
6      cons(e) <- fraction of b with an edge in G_b that is consistent with e
7  return disc, cons
```

## Properties

- The bootstrap needs B full searches. The searches are independent, so they can run in parallel.
- Example from the paper: if $A \to B$ appears in 40 % of the graphs and $A \circ\!\!\to B$ in another 40 %, the consistency frequency of $A \circ\!\!\to B$ is 80 % (Biza et al. 2025, p. 72).

## In ETIA-JAX

**Status:** planned (increment 10).

- **Plan.** Increment 10 ports the bootstrap confidence of the CRV module. The batched searches of ETIA-JAX suit many bootstrap runs.

## References

- Biza, K., Ntroumpogiannis, A., Triantafillou, S. and Tsamardinos, I. (2025). ETIA: Towards an automated causal discovery pipeline. In *Discovery Science (DS 2024)*, LNAI 15244, 65–80. Springer. [doi:10.1007/978-3-031-78980-9_5](https://doi.org/10.1007/978-3-031-78980-9_5)

## See also

[[Path-Queries]] · [[CausalLearner]] · [[PAG]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
