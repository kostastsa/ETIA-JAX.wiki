<!-- meta
title: K-fold protocol
kind: procedure
jax: planned (increment 9)
text: draft
-->

<sub>Tags: procedure · [Tuning and validation](Family-Tuning-Validation) · ETIA-JAX: planned (increment 9) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

The k-fold cross-validation protocol that OCT uses to evaluate a configuration.

## Description

**k-fold cross-validation** splits the rows into k folds of about equal size. For each fold, a method is trained on the other k − 1 folds and tested on the fold. The predictions of all folds together give an estimate of the out-of-sample performance.

ETIA uses k-fold protocols in two modules:

- **AFS** always uses 5-fold cross-validation to estimate the predictive performance of a configuration of feature selection and modeling (Biza et al. 2025, p. 70).
- **OCT** learns one causal graph per training fold. It pools the predictions of the test folds before it computes the performance of each node (Biza et al. 2024, Section IV).

**Selection bias of the best configuration.** When many configurations are compared, the performance of the best one is optimistically biased. The bootstrap bias corrected CV (BBC-CV) bootstraps the selection of the best configuration on the pooled out-of-sample predictions. It corrects the bias without extra model fits (Tsamardinos et al. 2018, abstract).

## Pseudo-code

```text
Input:  data D (n rows), k, method fit, metric
Output: pooled out-of-sample predictions and performance

1  split the rows of D into folds F_1..F_k at random (stratified for classes)
2  for j = 1..k:
3      model_j <- fit(D without F_j)
4      P[F_j] <- predictions of model_j on F_j
5  return P, metric(D, P)
```

## Properties

- Pooled predictions make the metric of all folds comparable, also for metrics such as the AUROC that do not average well over folds.
- With a small n, the estimate has a large variance.

## In ETIA-JAX

**Status:** planned (increment 9).

- **Plan.** Increment 9 ports the validation protocols of ETIA. ETIA's k-fold protocol expects three return values from an algorithm. NOTEARS and SAM return two, so the protocol stops with a `ValueError` in ETIA (README, increment 7).

## References

- Biza, K., Tsamardinos, I. and Triantafillou, S. (2024). Out-of-sample tuning for causal discovery. *IEEE Transactions on Neural Networks and Learning Systems* 35(4): 4963–4973. [doi:10.1109/TNNLS.2022.3185842](https://doi.org/10.1109/TNNLS.2022.3185842)
- Biza, K., Ntroumpogiannis, A., Triantafillou, S. and Tsamardinos, I. (2025). ETIA: Towards an automated causal discovery pipeline. In *Discovery Science (DS 2024)*, LNAI 15244, 65–80. Springer. [doi:10.1007/978-3-031-78980-9_5](https://doi.org/10.1007/978-3-031-78980-9_5)
- Tsamardinos, I., Greasidou, E. and Borboudakis, G. (2018). Bootstrapping the out-of-sample predictions for efficient and accurate cross-validation. *Machine Learning* 107: 1895–1922. [doi:10.1007/s10994-018-5714-4](https://doi.org/10.1007/s10994-018-5714-4)

## See also

[[OCT]] · [[CausalLearner]] · [[Predictive-Models]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
