<!-- meta
title: OCT
kind: procedure
jax: planned (increment 9)
text: draft
-->

<sub>Tags: procedure · [Tuning and validation](Family-Tuning-Validation) · ETIA-JAX: planned (increment 9) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

Out-of-sample causal tuning: select the configuration whose graph gives the best predictive models of the Markov blankets.

## Assumptions

- The data come from a causal Bayesian network (or a MAG) and are faithful to it.
- The predictive learner can learn the conditional distribution of each node given its Markov boundary, and it uses a proper scoring criterion (Biza et al. 2024, Theorem 1).

## Description

A causal discovery **configuration** is an algorithm with values for its hyperparameters (for example PC with FisherZ and alpha 0.01). Causal discovery is unsupervised, so standard cross-validation does not apply. OCT uses an indirect criterion (Biza et al. 2024, Section IV):

1. For each configuration and each training fold, learn a graph and read the [[Markov-Blanket]] of each node from it.
2. For each node, fit a predictive model on its Markov blanket and predict the test fold.
3. Pool the predictions of all folds. Measure the performance of each node by the mutual information between the node and its predictions, and average over the nodes.
4. **Sparsity penalty.** Some configurations have a performance that a permutation test cannot separate from the best one. Among them, select the configuration with the smallest Markov boundaries on average (Biza et al. 2024, Algorithm 4, p. 4967).

**Why it works.** The true graph gives the correct Markov boundary of each node. Thus it reaches the highest average performance in the large sample limit. Graphs whose Markov boundaries are supersets of the true ones can reach the same score. The sparsity penalty prefers the smaller sets (Biza et al. 2024, Theorem 1, p. 4967).

## Pseudo-code

```text
Input:  data D, configurations A, folds K, significance s
Output: selected configuration a*

1  for each configuration a in A:
2      for each fold k:  G <- a(train_k);  for each node X: fit model of X on MB_G(X), predict test_k
3      perf(a) <- mean over nodes of mutual information(X, pooled predictions of X)
4  a* <- argmax perf(a)
5  C <- {a : predictions of a are not significantly worse than those of a*}   # permutation test
6  return the a in C with the smallest mean Markov boundary size
```

## Properties

- OCT applies to mixed data and to algorithms with latent confounders, because it needs only the Markov boundaries (Biza et al. 2025, p. 71).
- In the comparisons of Biza et al. (2024), OCT performs better than tuning with BIC and with StARS.

## In ETIA-JAX

**Status:** planned (increment 9).

- **Plan.** Increment 9: OCT tuning of the causal configurations, the validation protocols, and the CausalLearner of ETIA (docs/increments.md).

## References

- Biza, K., Tsamardinos, I. and Triantafillou, S. (2024). Out-of-sample tuning for causal discovery. *IEEE Transactions on Neural Networks and Learning Systems* 35(4): 4963–4973. [doi:10.1109/TNNLS.2022.3185842](https://doi.org/10.1109/TNNLS.2022.3185842)
- Biza, K., Ntroumpogiannis, A., Triantafillou, S. and Tsamardinos, I. (2025). ETIA: Towards an automated causal discovery pipeline. In *Discovery Science (DS 2024)*, LNAI 15244, 65–80. Springer. [doi:10.1007/978-3-031-78980-9_5](https://doi.org/10.1007/978-3-031-78980-9_5)

## See also

[[K-Fold-Protocol]] · [[CausalLearner]] · [[Markov-Blanket]] · [[Predictive-Models]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
