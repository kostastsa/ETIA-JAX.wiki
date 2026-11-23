<!-- meta
title: Markov blanket
kind: concept
text: draft
-->

<sub>Tags: concept · [Feature selection](Family-Feature-Selection) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

The smallest set of variables that makes a target independent of all the other variables.

## Description

A **Markov blanket** of a variable T is a set $\mathrm{MB}(T)$ such that T is independent of all other variables given $\mathrm{MB}(T)$. A **Markov boundary** is a minimal Markov blanket. Many papers use "Markov blanket" for the minimal set.

**In a graph.** If the distribution is faithful to a [[Causal-DAG]], the Markov boundary is unique. It consists of the parents, the children and the spouses (other parents of the children) of T (Borboudakis and Tsamardinos 2019, Definition 1). In a [[MAG]], it consists of the adjacent nodes of T and the nodes that are reachable from T through a collider path (Biza et al. 2025, p. 67).

**Why it matters for prediction.** Given the Markov boundary, the other variables add no information about T. Thus the Markov boundary is the smallest set of features for an optimal predictive model of T, under faithfulness and with a perfect learner. Feature selection methods with causal foundations ([[FBED]], [[SES]], [[IAMB]]) estimate it with CI tests.

**Why it matters for causal tuning.** The true causal graph gives the correct Markov boundary of each node. [[OCT]] uses this fact. It ranks causal graphs by the predictive performance of models on their Markov boundaries (Biza et al. 2024).

## Properties

- **Uniqueness.** With a faithful distribution, the Markov boundary is unique. Without faithfulness, several Markov boundaries can exist. [[SES]] searches for several statistically equivalent sets.
- **Local discovery.** To find the Markov boundary of one target, no full graph is necessary. [[MMHC]] uses the local search MMPC for each variable.

## References

- Borboudakis, G. and Tsamardinos, I. (2019). Forward-backward selection with early dropping. *Journal of Machine Learning Research* 20(8): 1–39. [arXiv:1705.10770](https://arxiv.org/abs/1705.10770)
- Biza, K., Ntroumpogiannis, A., Triantafillou, S. and Tsamardinos, I. (2025). ETIA: Towards an automated causal discovery pipeline. In *Discovery Science (DS 2024)*, LNAI 15244, 65–80. Springer. [doi:10.1007/978-3-031-78980-9_5](https://doi.org/10.1007/978-3-031-78980-9_5)
- Biza, K., Tsamardinos, I. and Triantafillou, S. (2024). Out-of-sample tuning for causal discovery. *IEEE Transactions on Neural Networks and Learning Systems* 35(4): 4963–4973. [doi:10.1109/TNNLS.2022.3185842](https://doi.org/10.1109/TNNLS.2022.3185842)
- Aliferis, C. F., Statnikov, A., Tsamardinos, I., Mani, S. and Koutsoukos, X. D. (2010). Local causal and Markov blanket induction for causal discovery and feature selection for classification. Part I: algorithms and empirical evaluation. *Journal of Machine Learning Research* 11: 171–234. [JMLR](https://jmlr.org/papers/v11/aliferis10a.html)

## See also

[[FBED]] · [[SES]] · [[IAMB]] · [[OCT]] · [[d-separation]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
