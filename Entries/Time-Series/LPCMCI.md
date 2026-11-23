<!-- meta
title: LPCMCI
kind: algorithm
group: Tigramite
jax: done (increment 6, `etia_jax.search.lpcmci.lpcmci`)
text: draft
-->

<sub>Tags: algorithm · [Time series](Family-Time-Series) · Tigramite · ETIA-JAX: done (increment 6) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

Latent PCMCI: a time-series search that permits latent confounders.

## Assumptions

- Stationarity. Latent confounders can exist (no [[Causal-Sufficiency]] needed). Contemporaneous links are permitted. No selection variables.

## Description

FCI-type algorithms on time series ([[SVAR-FCI]]) have low recall under autocorrelation. Their CI tests use large conditioning sets without the parents, so the effect size is small. LPCMCI follows two design principles (Gerhardus and Runge 2020, Section 3):

1. **Default conditions.** Add the known parents of both nodes, $S_{\text{def}} = \mathrm{pa}(\{A, B\}) \setminus \{A, B\}$, to each conditioning set. This increases the test statistics. Taking the parents as default conditions improves the effect size over that of SVAR-FCI (Gerhardus and Runge 2020, Theorem 1).
2. **Find the parents early.** An iterative procedure with new orientation rules identifies parents during the edge removal phase, not only at the end. Each new parent becomes a default condition in the next iterations.

LPCMCI uses edge marks that also carry intermediate information ("middle marks") during the search. The output is a PAG over the time window.

## Pseudo-code

```text
Input:  time series, tau_max, CI test ci, alpha, number of iterations k
Output: PAG over the lagged window

1  G <- complete graph over the window with time-order marks
2  repeat k times:
3      remove edges with tests whose conditioning sets include the default conditions
4      apply the new orientation rules;  record the parents found so far
5  final removal phase with the default conditions and Possible-D-SEP-like sets
6  apply the FCI-type orientation rules
7  return G
```

## Properties

- LPCMCI is order-independent and sound, and it is complete in its oracle version (Gerhardus and Runge 2020, abstract).
- In the experiments of Gerhardus and Runge, LPCMCI has much higher recall than SVAR-FCI and SVAR-RFCI for autocorrelated series.

## In ETIA-JAX

**Status:** done (increment 6). Code: `etia_jax.search.lpcmci.lpcmci`.

- **Call.** `etia_jax.search.lpcmci.lpcmci(series, ci_name, tau_max, pc_alpha)`.
- **Agreement with ETIA.** LPCMCI gives the same graph as tigramite 5.2 in 85 of 85 searches (README, increment 6).
- **License.** `lpcmci.py` is derived from tigramite 5.2 (GNU GPL v3.0).

## References

- Gerhardus, A. and Runge, J. (2020). High-recall causal discovery for autocorrelated time series with latent confounders. In *Advances in Neural Information Processing Systems 33 (NeurIPS)*. [arXiv:2007.01884](https://arxiv.org/abs/2007.01884)
- Runge, J. and contributors. *Tigramite: causal inference and causal discovery for time series* (Python package), version 5.2. [GitHub](https://github.com/jakobrunge/tigramite)

**Not verified.** I did not check the exact orientation rules and the "middle marks" of LPCMCI against the paper in detail. The pseudo-code is a summary.

## See also

[[SVAR-FCI]] · [[PCMCI-Plus]] · [[FCI]] · [[PAG]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
