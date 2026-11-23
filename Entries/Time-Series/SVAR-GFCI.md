<!-- meta
title: SVAR-GFCI
kind: algorithm
group: Tetrad
jax: done (increment 6, `etia_jax.search.svar`)
text: draft
-->

<sub>Tags: algorithm · [Time series](Family-Time-Series) · Tetrad · ETIA-JAX: done (increment 6) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

GFCI on a lagged table with tier knowledge, with each change copied to the other lags.

## Assumptions

- The same as [[SVAR-FCI]]: a stationary process with a repeating structure. Latent processes can exist.
- A consistent score and a CI test.

## Description

SVAR-GFCI is the time-series version of [[GFCI]] (Malinsky and Spirtes 2018). It has the same two changes as SVAR-FCI:

1. **Time order** as tier knowledge.
2. **Repeating structure**: each edge removal and each orientation is copied to the homologous pairs at the other lags.

The first step is a score-based search over the lagged table (an FGES that also copies each edge to its homologous pairs). Then the GFCI steps follow: CI tests remove edges, the collider rule uses the score-based pattern, and the FCI rules orient the marks.

## Pseudo-code

```text
Input:  time series, tau_max, score S, CI test ci, alpha
Output: PAG over the lagged window

1  D <- lagged table;  K <- tiers of the time steps
2  PAT <- FGES on D with K, adding each edge together with its homologous edges
3  continue with the GFCI steps (edge removal, colliders, Possible-D-SEP, FCI rules)
4  copy each removal and each mark to the homologous pairs
5  return the PAG
```

## Properties

- Malinsky and Spirtes compare SVAR-FCI and SVAR-GFCI in simulations. The score-based start of SVAR-GFCI gives a different trade-off of precision and recall (Malinsky and Spirtes 2018).

## In ETIA-JAX

**Status:** done (increment 6). Code: `etia_jax.search.svar`.

- **Call.** `etia_jax.search.svar.svargfci(ci, score, alpha, knowledge=...)`.
- **Two modes.** With `tetrad_compat=True`, the search copies Tetrad 7.6.5 `SvarGfci`, which uses its own older FGES class (`SvarFges`) that also copies each edge (README, increment 6).
- **Agreement with ETIA.** All reference searches agree. For 8 SVAR-GFCI searches, two score changes are equal except for rounding. Tetrad orders them by its own rounding, so the test also accepts the other order (README, increment 6).
- **Speed.** SVAR-GFCI of ETIA-JAX is slower than Tetrad, because its FGES runs in Python.

## References

- Malinsky, D. and Spirtes, P. (2018). Causal structure learning from multivariate time series in settings with unmeasured confounding. In *Proceedings of the 2018 ACM SIGKDD Workshop on Causal Discovery*, PMLR 92: 23–47. [PMLR](https://proceedings.mlr.press/v92/malinsky18a.html)
- Ogarrio, J. M., Spirtes, P. and Ramsey, J. (2016). A hybrid causal search algorithm for latent variable models. In *Proceedings of the 8th International Conference on Probabilistic Graphical Models (PGM)*, PMLR 52: 368–379. [PMLR](https://proceedings.mlr.press/v52/ogarrio16.html)

**Not verified.** The corpus paper describes SVAR-GFCI more briefly than SVAR-FCI. The details of the edge copies in the FGES step follow the ETIA-JAX README and code.

## See also

[[SVAR-FCI]] · [[GFCI]] · [[FGES]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
