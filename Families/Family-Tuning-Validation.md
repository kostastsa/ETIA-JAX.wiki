<!-- meta
title: Tuning and validation
-->

## Summary

Methods that select a causal discovery configuration (algorithm, test, parameters) from data with out-of-sample prediction.

## Shared structure

Each causal discovery algorithm has hyperparameters (a CI test, alpha, a score, a penalty). Different values give different graphs, and the true graph is not known. The members of this family select a configuration from the data:

1. A **configuration generator** makes the candidate configurations ([[CausalLearner]]).
2. An **evaluation protocol** splits the data ([[K-Fold-Protocol]]).
3. A **criterion** ranks the configurations. [[OCT]] uses the out-of-sample performance of [[Predictive-Models]] of each node on its [[Markov-Blanket]]. It adds a penalty for large Markov blankets (Biza et al. 2024).

## Members

The table comes from the meta data of the entries (`python3 _tools/wiki.py build`).

<!-- members -->
| Entry | Kind | Summary | In ETIA-JAX | Text | Review |
|---|---|---|---|---|---|
| [[CausalLearner]] | procedure | The ETIA pipeline that runs the tuning and returns the selected causal graph. | planned (inc. 9) | draft | ❌ |
| [K-fold protocol](K-Fold-Protocol) | procedure | The k-fold cross-validation protocol that OCT uses to evaluate a configuration. | planned (inc. 9) | draft | ❌ |
| [[OCT]] | procedure | Out-of-sample causal tuning: select the configuration whose graph gives the best predictive models of the Markov blankets. | planned (inc. 9) | draft | ❌ |
<!-- /members -->

## Relations to other families

- Each search family provides candidate configurations.
- [[Family-Feature-Selection]]: AFS reduces the variables before the tuning.
- [[Family-Causal-Inference]]: CRV uses the selected graph.

## References

- Biza, K., Tsamardinos, I. and Triantafillou, S. (2024). Out-of-sample tuning for causal discovery. *IEEE Transactions on Neural Networks and Learning Systems* 35(4): 4963–4973. [doi:10.1109/TNNLS.2022.3185842](https://doi.org/10.1109/TNNLS.2022.3185842)
- Biza, K., Ntroumpogiannis, A., Triantafillou, S. and Tsamardinos, I. (2025). ETIA: Towards an automated causal discovery pipeline. In *Discovery Science (DS 2024)*, LNAI 15244, 65–80. Springer. [doi:10.1007/978-3-031-78980-9_5](https://doi.org/10.1007/978-3-031-78980-9_5)
- Tsamardinos, I., Greasidou, E. and Borboudakis, G. (2018). Bootstrapping the out-of-sample predictions for efficient and accurate cross-validation. *Machine Learning* 107: 1895–1922. [doi:10.1007/s10994-018-5714-4](https://doi.org/10.1007/s10994-018-5714-4)
