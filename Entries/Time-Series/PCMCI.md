<!-- meta
title: PCMCI
kind: algorithm
group: Tigramite
jax: done (increment 6, `etia_jax.search.pcmci.pcmci`)
text: draft
-->

<sub>Tags: algorithm · [Time series](Family-Time-Series) · Tigramite · ETIA-JAX: done (increment 6) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

A PC-like selection of the lagged parents, then the momentary conditional independence (MCI) tests.

## Assumptions

- Causal sufficiency, stationarity, and no contemporaneous causal links (Runge et al. 2019).
- Causal Markov condition and faithfulness for the time-series graph.

## Description

Autocorrelation makes standard tests on time series unreliable: large conditioning sets reduce the power, and small ones leave spurious links. PCMCI has two stages (Runge et al. 2019, "PCMCI approach"):

1. **PC1 condition selection.** For each variable $X^j_t$, start with all lagged variables up to $\tau_{\max}$ as preliminary parents $\hat P(X^j_t)$. Remove the variables that are independent of $X^j_t$. Then remove the variables that become independent given the strongest remaining parent, then given the two strongest, and so on. The result is a small set that contains the true parents with high probability, together with some false positives.
2. **MCI tests.** For each pair, test

$$
X^i_{t-\tau} \perp X^j_t \mid \hat P(X^j_t) \setminus \{X^i_{t-\tau}\},\ \hat P(X^i_{t-\tau}).
$$

The parents of $X^j_t$ remove indirect paths. The parents of $X^i_{t-\tau}$ remove the effect of autocorrelation of the cause. A link is in the graph when the MCI test rejects independence.

Both stages can use any CI test, for example [[ParCorr]], [[GPDC]] or [[CMIknn]].

## Pseudo-code

```text
Input:  time series (T x N), tau_max, CI test ci, pc_alpha, alpha
Output: lagged links with p-values

1  for each j:                                         # PC1
2      P(j) <- {X^i_{t-tau} : i in 1..N, 1 <= tau <= tau_max}
3      for p = 0, 1, 2, ...:
4          for each X in P(j):  S <- the p strongest other members of P(j)
5              if ci(X, X^j_t, S) gives p-value > pc_alpha: remove X from P(j)
6  for each (i, j, tau):                               # MCI
7      p_ij(tau) <- ci(X^i_{t-tau}, X^j_t, P(j) \ {X^i_{t-tau}} + P(i) shifted by tau)
8  return the links with p_ij(tau) <= alpha
```

## Properties

- PCMCI has higher detection power than PC and full conditioning in the presence of autocorrelation, in the experiments of Runge et al. (2019).
- The MCI statistic also measures the causal strength of a link.
- PCMCI does not find contemporaneous links. [[PCMCI-Plus]] adds them.

## In ETIA-JAX

**Status:** done (increment 6). Code: `etia_jax.search.pcmci.pcmci`.

- **Call.** `etia_jax.search.pcmci.pcmci(series, ci_name, tau_max, pc_alpha)`. The result has the tigramite graph and the ETIA mark matrix (`etia_matrix`).
- **Batches.** One lagged matrix holds the rows of tigramite (t = 2 τ_max … T − 1), and the CI tests run on it in batches.
- **Agreement with ETIA.** PCMCI gives the same graph as tigramite 5.2 in 84 of 85 searches. The other search uses GPDC or CMIsymb, whose p-values are random (README, increment 6).

## References

- Runge, J., Nowack, P., Kretschmer, M., Flaxman, S. and Sejdinovic, D. (2019). Detecting and quantifying causal associations in large nonlinear time series datasets. *Science Advances* 5(11): eaau4996. [doi:10.1126/sciadv.aau4996](https://doi.org/10.1126/sciadv.aau4996)
- Runge, J. and contributors. *Tigramite: causal inference and causal discovery for time series* (Python package), version 5.2. [GitHub](https://github.com/jakobrunge/tigramite)

## See also

[[PCMCI-Plus]] · [[LPCMCI]] · [[ParCorr]] · [[Granger-Causality]] · [[PC]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
