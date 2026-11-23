<!-- meta
title: Causal inference
-->

## Summary

Methods that use a causal graph to answer causal questions: paths, adjustment sets, effect estimation and edge confidence (the CRV module of ETIA).

## Shared structure

A causal graph is a means, not the end. The members of this family use a graph (known or estimated) to answer questions:

- **Identification.** Can the effect of X on Y be computed from observational data? The [[Do-Calculus]] answers this for a DAG. [[Adjustment-Sets]] give the effect by adjustment, also in a CPDAG, MAG or PAG.
- **Uncertain graph.** [[IDA]] gives one possible effect for each DAG of the class. [[Instrumental-Variables]] estimate an effect when no adjustment set exists.
- **Reading the graph.** [[Path-Queries]] list the causal, possibly causal and confounding paths between two variables.
- **Confidence.** [[Bootstrap-Edge-Confidence]] measures how stable each edge and path is over bootstrap samples.

ETIA's CRV module has the adjustment sets, the confidence measures and the visualization (Biza et al. 2025, Section 4.3).

## Members

The table comes from the meta data of the entries (`python3 _tools/wiki.py build`).

<!-- members -->
| Entry | Kind | Summary | In ETIA-JAX | Text | Review |
|---|---|---|---|---|---|
| [Adjustment sets](Adjustment-Sets) | procedure | Sets of covariates that give an unbiased estimate of a causal effect by adjustment (back-door and generalized criteria). | planned (inc. 10) | draft | ❌ |
| [Bootstrap edge confidence](Bootstrap-Edge-Confidence) | procedure | The frequency of each edge and mark over bootstrap samples, as a confidence measure. | planned (inc. 10) | draft | ❌ |
| [Do-calculus](Do-Calculus) | concept | Three rules that transform expressions with the do operator into expressions of observational distributions. |  | draft | ❌ |
| [[IDA]] | algorithm | Intervention calculus when the DAG is absent: a set of possible effects, one for each DAG in the CPDAG. | no | draft | ❌ |
| [Instrumental variables](Instrumental-Variables) | concept | Estimation of a causal effect with a variable that changes the treatment but has no other path to the outcome. |  | draft | ❌ |
| [Path queries](Path-Queries) | procedure | Queries for directed, bidirected and possibly directed paths between variables in a DAG, CPDAG, MAG or PAG. | planned (inc. 10) | draft | ❌ |
<!-- /members -->

## Relations to other families

- [[Foundations]]: the [[d-separation]] criterion and the graph types ([[CPDAG]], [[PAG]]) are the basis of all members.
- [[Family-Tuning-Validation]]: the CausalLearner gives the graph that CRV uses.
- [[Family-Constraint-Based]]: IDA uses the CPDAG of PC.

## References

- Pearl, J. (2009). *Causality: Models, Reasoning, and Inference*, 2nd edition. Cambridge University Press.
- Perković, E., Textor, J., Kalisch, M. and Maathuis, M. H. (2018). Complete graphical characterization and construction of adjustment sets in Markov equivalence classes of ancestral graphs. *Journal of Machine Learning Research* 18(220): 1–62. [JMLR](https://jmlr.org/papers/v18/16-319.html)
- Maathuis, M. H., Kalisch, M. and Bühlmann, P. (2009). Estimating high-dimensional intervention effects from observational data. *Annals of Statistics* 37(6A): 3133–3164. [doi:10.1214/09-AOS685](https://doi.org/10.1214/09-AOS685)
- Biza, K., Ntroumpogiannis, A., Triantafillou, S. and Tsamardinos, I. (2025). ETIA: Towards an automated causal discovery pipeline. In *Discovery Science (DS 2024)*, LNAI 15244, 65–80. Springer. [doi:10.1007/978-3-031-78980-9_5](https://doi.org/10.1007/978-3-031-78980-9_5)
