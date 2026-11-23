<!-- meta
title: PCMCI+
kind: algorithm
group: Tigramite
jax: done (increment 6, `etia_jax.search.pcmci.pcmciplus`)
text: draft
-->

<sub>Tags: algorithm · [Time series](Family-Time-Series) · Tigramite · ETIA-JAX: done (increment 6) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

PCMCI with contemporaneous edges and their orientation.

## Assumptions

- Causal sufficiency and stationarity. Contemporaneous links are permitted (Runge 2020).
- Causal Markov condition and faithfulness.

## Description

PCMCI+ extends [[PCMCI]] to contemporaneous links ($\tau = 0$). It has two changes (Runge 2020, Section 1):

1. **Separate removal phases.** The edge removal runs first for the lagged links (Algorithm 1, the lagged skeleton phase), and then for the contemporaneous links. The lagged phase uses much fewer CI tests.
2. **MCI conditioning sets.** In the contemporaneous phase, the conditioning sets of each test include the lagged parents of both nodes, as in the MCI test. This increases the effect size of the tests under autocorrelation.

After the skeleton, PCMCI+ orients the contemporaneous edges with collider and orientation rules (Algorithm 2). Lagged links are oriented by the time order.

## Pseudo-code

```text
Input:  time series, tau_max, CI test ci, pc_alpha
Output: time-series CPDAG (lagged and contemporaneous links)

1  B(j) <- lagged parents of each X^j_t from the PC1-like lagged phase
2  for each pair with tau = 0 (and remaining lagged pairs):
3      for p = 0, 1, 2, ...:
4          for subsets S of contemporaneous adjacent nodes, |S| = p:
5              remove the edge if ci(X^i_{t-tau}, X^j_t, S + B(j) + B(i) shifted) shows independence
6  orient contemporaneous colliders (with the separating sets) and apply the orientation rules
7  return the graph
```

## Properties

- **Soundness and completeness.** Under its assumptions, Algorithm 2 returns the correct adjacencies, and the oracle version gives the correct equivalence class (Runge 2020, Theorem 1).
- PCMCI+ benefits from strong autocorrelation. It has higher adjacency detection power, especially more orientation recall for contemporaneous links, than other methods in the experiments of Runge (2020).

## In ETIA-JAX

**Status:** done (increment 6). Code: `etia_jax.search.pcmci.pcmciplus`.

- **Call.** `etia_jax.search.pcmci.pcmciplus(series, ci_name, tau_max, pc_alpha)`.
- **Agreement with ETIA.** PCMCI+ gives the same graph as tigramite 5.2 in 83 of 85 searches. The other searches use GPDC or CMIsymb, whose p-values are random (README, increment 6).

## References

- Runge, J. (2020). Discovering contemporaneous and lagged causal relations in autocorrelated nonlinear time series datasets. In *Proceedings of the 36th Conference on Uncertainty in Artificial Intelligence (UAI)*, PMLR 124. [arXiv:2003.03685](https://arxiv.org/abs/2003.03685)
- Runge, J. and contributors. *Tigramite: causal inference and causal discovery for time series* (Python package), version 5.2. [GitHub](https://github.com/jakobrunge/tigramite)

## See also

[[PCMCI]] · [[LPCMCI]] · [[Meek-Rules]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
