<!-- meta
title: Predictive models
kind: procedure
jax: planned (increment 8)
text: draft
-->

<sub>Tags: procedure · [Feature selection](Family-Feature-Selection) · ETIA-JAX: planned (increment 8) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

The regressors and classifiers that ETIA uses to measure the predictive value of a feature set or a graph.

## Description

ETIA uses predictive models in two places:

1. **Feature selection (AFS).** For each outcome, AFS selects a feature set with [[FBED]] or [[SES]] and fits a predictive model on it. The current implementation optimizes the hyperparameters of random forests and linear regression. The estimation protocol is 5-fold cross-validation (Biza et al. 2025, p. 70).
2. **Causal tuning ([[OCT]]).** For each candidate graph, OCT fits a model of each node on its Markov boundary. Then it measures the out-of-sample performance (Biza et al. 2024, Algorithm 3).

**Performance measures.** AFS uses the AUROC for binary outcomes, the average one-vs-rest AUROC for multi-class outcomes, and $R^2$ for continuous outcomes (Biza et al. 2025, p. 70). OCT uses the mutual information between a variable and its predictions, so that it can average over continuous and discrete variables (Biza et al. 2024).

## Pseudo-code

```text
Input:  data D, target T, feature set F, model family M, folds K
Output: out-of-sample performance

1  for each fold k:
2      fit model M of T on F with the training rows of fold k (tune hyperparameters inside)
3      predict T on the test rows of fold k
4  pool the predictions of all folds
5  return AUROC / R^2 (AFS) or mutual information (OCT) of the pooled predictions
```

## Properties

- The predictive model must be flexible enough to learn the conditional distribution of a node given its Markov boundary. OCT needs this condition in its theorem (Biza et al. 2024, Theorem 1).
- A random forest is flexible but slow and not differentiable.

## In ETIA-JAX

**Status:** planned (increment 8).

- **Plan.** Increment 8: an MLP and a linear model in JAX replace the random forest of ETIA (docs/increments.md).

## References

- Biza, K., Ntroumpogiannis, A., Triantafillou, S. and Tsamardinos, I. (2025). ETIA: Towards an automated causal discovery pipeline. In *Discovery Science (DS 2024)*, LNAI 15244, 65–80. Springer. [doi:10.1007/978-3-031-78980-9_5](https://doi.org/10.1007/978-3-031-78980-9_5)
- Biza, K., Tsamardinos, I. and Triantafillou, S. (2024). Out-of-sample tuning for causal discovery. *IEEE Transactions on Neural Networks and Learning Systems* 35(4): 4963–4973. [doi:10.1109/TNNLS.2022.3185842](https://doi.org/10.1109/TNNLS.2022.3185842)

## See also

[[OCT]] · [[K-Fold-Protocol]] · [[FBED]] · [[SES]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
