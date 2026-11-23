<!-- meta
title: CausalLearner
kind: procedure
jax: planned (increment 9)
text: draft
-->

<sub>Tags: procedure · [Tuning and validation](Family-Tuning-Validation) · ETIA-JAX: planned (increment 9) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

The ETIA pipeline that runs the tuning and returns the selected causal graph.

## Description

ETIA has three modules (Biza et al. 2025, Section 4, p. 68):

1. **AFS** (automated feature selection) finds the Markov boundary of each outcome of interest.
2. **CL** (causal learning) searches over causal discovery configurations and selects one with [[OCT]].
3. **CRV** (causal reasoning and visualization) extracts causal information from the selected graph.

The **CausalLearner** is the main class of the CL module. Its input is a data set over the outcomes of interest and the Markov boundaries from AFS. Its output is the selected causal configuration and the matrix of its causal graph (Biza et al. 2025, Section 4.2, p. 70).

Its parts:

- **Configuration generator.** It decides which algorithms to apply and the ranges of their hyperparameters. The current version uses a grid search (Biza et al. 2025, p. 70). The algorithms come from Tetrad (PC variants, FGES, FCI variants, GFCI), tigramite, causalnex and cdt.
- **Configuration evaluator.** It runs OCT with a k-fold protocol and returns the winner.
- **Prior knowledge.** CL can take required or forbidden edges and nodes without incoming edges (Biza et al. 2025, p. 71).

## Pseudo-code

```text
Input:  data D, outcomes, Markov boundaries from AFS, configuration grid A
Output: selected configuration and its graph

1  V <- outcomes + union of their Markov boundaries
2  A <- configurations for the data type of V (algorithm, test or score, hyperparameters)
3  a* <- OCT(D[V], A, folds)
4  G <- a*(D[V])                                         # refit on all data
5  return a*, G
```

## Properties

- When AFS removes variables, the selected variables are not causally sufficient in general. Thus CL must use algorithms that permit latent confounders (Biza et al. 2025, p. 74).

## In ETIA-JAX

**Status:** planned (increment 9).

- **Plan.** Increment 9 ports the CausalLearner with OCT and the validation protocols (docs/increments.md).

## References

- Biza, K., Ntroumpogiannis, A., Triantafillou, S. and Tsamardinos, I. (2025). ETIA: Towards an automated causal discovery pipeline. In *Discovery Science (DS 2024)*, LNAI 15244, 65–80. Springer. [doi:10.1007/978-3-031-78980-9_5](https://doi.org/10.1007/978-3-031-78980-9_5)
- Biza, K., Tsamardinos, I. and Triantafillou, S. (2024). Out-of-sample tuning for causal discovery. *IEEE Transactions on Neural Networks and Learning Systems* 35(4): 4963–4973. [doi:10.1109/TNNLS.2022.3185842](https://doi.org/10.1109/TNNLS.2022.3185842)

## See also

[[OCT]] · [[K-Fold-Protocol]] · [[Family-Tuning-Validation]] · [[Family-Causal-Inference]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
