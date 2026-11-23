<!-- meta
title: Granger causality
kind: concept
text: draft
-->

<sub>Tags: concept · [Time series](Family-Time-Series) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

X Granger-causes Y when the past of X improves the prediction of Y given the past of Y.

## Description

Granger defines a causal relation between time series by prediction (Granger 1969). X Granger-causes Y if the past of X improves the prediction of $Y_t$. The comparison is with the prediction from the past of Y and of the other observed series. In a vector autoregression (VAR), this is a test that the coefficients of the lags of X in the equation of Y are zero.

**In terms of conditional independence.** For a set of observed series, X does not Granger-cause Y if and only if

$$
Y_t \perp X_{t-1}, X_{t-2}, \dots \mid Y_{t-1}, Y_{t-2}, \dots, \text{other series in the past}.
$$

Thus Granger causality is a special case of a CI-based approach with full conditioning on the past. Runge et al. note that Granger causality and its information-theoretic extensions essentially use independence relations (Runge et al. 2023, p. 14).

## Properties

- **No contemporaneous links.** Granger causality uses only lagged relations. Thus it cannot find instantaneous effects (Runge et al. 2023, Table 1).
- **Causal sufficiency.** A latent common driver of X and Y can make X Granger-cause Y without a causal link.
- **Curse of dimensionality.** The full past of all series gives large conditioning sets, and the tests lose power. [[PCMCI]] reduces the conditioning sets with its PC1 step.

## References

- Granger, C. W. J. (1969). Investigating causal relations by econometric models and cross-spectral methods. *Econometrica* 37(3): 424–438. [doi:10.2307/1912791](https://doi.org/10.2307/1912791)
- Runge, J., Gerhardus, A., Varando, G., Eyring, V. and Camps-Valls, G. (2023). Causal inference for time series. *Nature Reviews Earth & Environment* 4: 487–505. [doi:10.1038/s43017-023-00431-y](https://doi.org/10.1038/s43017-023-00431-y)

**Not verified.** The bibliographic data of Granger (1969) and Runge et al. (2023) come from memory and the reference list of the corpus copy. The corpus copy of Runge et al. (2023) is a preprint without the journal page numbers.

## See also

[[PCMCI]] · [[PCMCI-Plus]] · [[Family-Time-Series]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
