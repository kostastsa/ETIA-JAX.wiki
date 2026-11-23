<!-- meta
title: SVAR-FCI
kind: algorithm
group: Tetrad
jax: done (increment 6, `etia_jax.search.svar`)
text: draft
-->

<sub>Tags: algorithm · [Time series](Family-Time-Series) · Tetrad · ETIA-JAX: done (increment 6) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

FCI on a lagged table with tier knowledge, with each removal and mark copied to the other lags.

## Assumptions

- A stationary structural VAR process with a *repeating* causal structure: $X_{i,t-h} \to X_{j,t}$ if and only if $X_{i,t-h-m} \to X_{j,t-m}$ for all $m$ (Malinsky and Spirtes 2018, p. 26).
- Latent processes can exist (no [[Causal-Sufficiency]] needed). Contemporaneous edges are permitted.
- Causal Markov and faithfulness for the time-series DAG.

## Description

SVAR-FCI applies [[FCI]] to a window of the time series: a lagged table with the variables at times t, t − 1, …, t − τ_max. It changes FCI in two ways (Malinsky and Spirtes 2018, Section 3, p. 32):

1. **Time order.** A variable cannot cause a variable at an earlier time. SVAR-FCI uses this as [[Background-Knowledge]] (tiers): it restricts the possible conditioning sets and orients the edges that go forward in time.
2. **Repeating structure.** When SVAR-FCI removes an edge or orients a mark, it makes the same change for all **homologous** pairs: the pairs of the same two variables with the same time difference at the other lags (Malinsky and Spirtes 2018, Definition 3.1, p. 32).

The output is a PAG over the window.

## Pseudo-code

```text
Input:  time series (T x N), tau_max, CI test ci, alpha
Output: PAG over the lagged window

1  D <- lagged table with columns X1..XN at t, t-1, ..., t-tau_max
2  K <- tiers: one tier per time step (later steps cannot cause earlier ones)
3  run FAS with K;  when an edge is removed, also remove its homologous edges
4  orient colliders and run Possible-D-SEP, with K and with homologous copies
5  apply the FCI rules;  copy each new mark to the homologous edges
6  return the PAG
```

## Properties

- SVAR-FCI allows contemporaneous edges, unlike the earlier tsFCI of Entner and Hoyer (Malinsky and Spirtes 2018, p. 31).
- The copies to homologous pairs use the data of all lags for each decision. Thus fewer tests decide more edges.
- With strong autocorrelation, the conditioning sets are often large, and the CI tests lose power. [[LPCMCI]] addresses this (Gerhardus and Runge 2020).

## In ETIA-JAX

**Status:** done (increment 6). Code: `etia_jax.search.svar`.

- **Call.** `etia_jax.search.svar.svarfci(ci, alpha, knowledge=...)`. The lagged table comes from `etia_jax.data.svar.lagged_table`, and the tiers from `Knowledge.time_lagged`.
- **Two modes.** The default uses tier knowledge with the FCI of ETIA-JAX. With `tetrad_compat=True`, the search copies Tetrad 7.6.5 `SvarFci`: a mark is copied only when the first node is in the later tier (README, increment 6).
- **Agreement with ETIA.** All reference searches of the Tetrad algorithms with tiers agree (448 searches with SVAR-FCI, SVAR-GFCI and the other algorithms) (README, increment 6).

## References

- Malinsky, D. and Spirtes, P. (2018). Causal structure learning from multivariate time series in settings with unmeasured confounding. In *Proceedings of the 2018 ACM SIGKDD Workshop on Causal Discovery*, PMLR 92: 23–47. [PMLR](https://proceedings.mlr.press/v92/malinsky18a.html)
- Gerhardus, A. and Runge, J. (2020). High-recall causal discovery for autocorrelated time series with latent confounders. In *Advances in Neural Information Processing Systems 33 (NeurIPS)*. [arXiv:2007.01884](https://arxiv.org/abs/2007.01884)

## See also

[[SVAR-GFCI]] · [[FCI]] · [[LPCMCI]] · [[Background-Knowledge]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
