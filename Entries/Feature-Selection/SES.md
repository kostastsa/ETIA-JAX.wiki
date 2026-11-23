<!-- meta
title: SES
kind: algorithm
jax: planned (increment 8)
text: draft
-->

<sub>Tags: algorithm · [Feature selection](Family-Feature-Selection) · ETIA-JAX: planned (increment 8) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

Statistically equivalent signatures: a search for several equivalent Markov blankets.

## Assumptions

- CI tests that fit the data type of the target (classification, regression or survival).
- For the causal guarantee: faithfulness and perfect tests.

## Description

Many data sets have several feature subsets with the same predictive performance, for example because some features are almost copies of each other. Most feature selection methods return only one subset. **SES** (statistically equivalent signatures) attempts to identify multiple predictive feature subsets whose performances are statistically equivalent (Lagani et al. 2017, abstract).

SES extends the max-min parents and children search (MMPC). Let X be a selected variable, and let Y become independent of the target given a set that contains X. If X also becomes independent given the same set with Y in place of X, X and Y are **equivalent**. SES keeps such equivalent variables in groups. Each combination of one variable from each group gives one signature.

## Pseudo-code

```text
Input:  data, target T, CI test ci, alpha, max conditioning size k
Output: signature groups Q_1, ..., Q_m

1  S <- empty;  each selected variable X has a group Q_X = {X}
2  repeat (forward, MMPC-like):
3      X* <- the variable with the max over candidates of the min association with T given subsets of S (size <= k)
4      add X* to S
5      for each candidate Y that becomes independent of T given a set Z containing X*:
6          if X* is also independent of T given (Z - {X*}) + {Y}:  add Y to Q_{X*}
7  backward: remove the members of S that become independent given subsets of S
8  return the groups;  each choice of one member per group is a signature
```

## Properties

- SES subsumes and extends earlier algorithms such as MMPC (Lagani et al. 2017, abstract).
- Under faithfulness and with perfect tests, SES returns the causal neighbors (direct causes and direct effects) of the target (Biza et al. 2025, p. 70).
- SES is implemented in the R package MXM, for classification, regression and survival analysis.

## In ETIA-JAX

**Status:** planned (increment 8).

- **Plan.** Increment 8 ports AFS with FBED and SES. ETIA calls the R code `ses_with_idx.R` (package MXM).

## References

- Lagani, V., Athineou, G., Farcomeni, A., Tsagris, M. and Tsamardinos, I. (2017). Feature selection with the R package MXM: discovering statistically equivalent feature subsets. *Journal of Statistical Software* 80(7): 1–25. [doi:10.18637/jss.v080.i07](https://doi.org/10.18637/jss.v080.i07)
- Biza, K., Ntroumpogiannis, A., Triantafillou, S. and Tsamardinos, I. (2025). ETIA: Towards an automated causal discovery pipeline. In *Discovery Science (DS 2024)*, LNAI 15244, 65–80. Springer. [doi:10.1007/978-3-031-78980-9_5](https://doi.org/10.1007/978-3-031-78980-9_5)

**Not verified.** The rule for equivalent variables in step 5 to 6 of the pseudo-code is a summary. I did not check it line by line against the algorithm in Lagani et al. (2017). The journal data (JSS 80(7), 2017) come from memory, because the corpus has the arXiv version.

## See also

[[FBED]] · [[Markov-Blanket]] · [[MMHC]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
