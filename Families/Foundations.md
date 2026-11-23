<!-- meta
title: Foundations
-->

## Summary

The graphical and probabilistic concepts that all the other families use: causal graphs, separation, equivalence classes and orientation rules.

## Shared structure

This is not a family of algorithms. It holds the concepts and procedures that the families share:

- **Graphs.** A [[Causal-DAG]] and its [[Structural-Causal-Model]]. With latent variables, a [[MAG]]. ETIA stores all graphs in one [[Graph-Encoding]].
- **From graph to independence.** [[d-separation]] reads the conditional independences of a graph.
- **Assumptions that connect the two.** The [[Causal-Markov-Condition]] (graph to independence), [[Faithfulness]] (independence to graph) and [[Causal-Sufficiency]] (no latent common causes).
- **Limits of observational data.** [[Markov-Equivalence]]: different graphs can imply the same independences. A [[CPDAG]] or a [[PAG]] represents a class.
- **Procedures that most searches use.** The [[Meek-Rules]], the [[Zhang-Orientation-Rules]] with [[Discriminating-Path]]s, [[Background-Knowledge]], and [[Graph-Metrics]] for the evaluation.

## Members

The table comes from the meta data of the entries (`python3 _tools/wiki.py build`).

<!-- members -->
### Assumptions

| Entry | Kind | Summary | In ETIA-JAX | Text | Review |
|---|---|---|---|---|---|
| [Causal Markov condition](Causal-Markov-Condition) | concept | The assumption that each variable is independent of its non-descendants given its parents in the causal DAG. |  | draft | ❌ |
| [Causal sufficiency](Causal-Sufficiency) | concept | The assumption that no unmeasured variable is a common cause of two measured variables. |  | draft | ❌ |
| [[Faithfulness]] | concept | The assumption that each conditional independence in the distribution follows from d-separation in the causal graph. |  | draft | ❌ |

### Equivalence classes

| Entry | Kind | Summary | In ETIA-JAX | Text | Review |
|---|---|---|---|---|---|
| [[CPDAG]] | concept | The graph that represents a Markov equivalence class of DAGs: an edge is directed when all DAGs in the class agree on its direction. |  | draft | ❌ |
| [[MAG]] | concept | A maximal ancestral graph: the marginal of a DAG over the observed variables when latent and selection variables can exist. |  | draft | ❌ |
| [Markov equivalence](Markov-Equivalence) | concept | Two graphs are Markov equivalent when they imply the same conditional independences. |  | draft | ❌ |
| [[PAG]] | concept | The graph that represents a Markov equivalence class of MAGs. A circle mark means that the class contains both marks. |  | draft | ❌ |

### Orientation rules

| Entry | Kind | Summary | In ETIA-JAX | Text | Review |
|---|---|---|---|---|---|
| [Discriminating path](Discriminating-Path) | concept | A path that decides whether a node is a collider on it. Rule R4 of FCI uses it. |  | draft | ❌ |
| [Meek rules](Meek-Rules) | procedure | Four rules that orient the undirected edges of a pattern so that no new collider and no directed cycle occurs. | done (inc. 3) | draft | ❌ |
| [Zhang orientation rules](Zhang-Orientation-Rules) | procedure | The rules R0 to R10 that orient the marks of a PAG. With them, FCI is complete. | done (inc. 4) | draft | ❌ |

| Entry | Kind | Summary | In ETIA-JAX | Text | Review |
|---|---|---|---|---|---|
| [Background knowledge](Background-Knowledge) | procedure | Required and forbidden edges, and tiers (for example time steps), that a search must obey. | done (inc. 6) | draft | ❌ |
| [Causal DAG](Causal-DAG) | concept | A directed acyclic graph in which an edge X -> Y means that X is a direct cause of Y relative to the set of variables. |  | draft | ❌ |
| [[d-separation]] | concept | A graphical criterion that tells which conditional independences a DAG implies. m-separation extends it to MAGs. |  | draft | ❌ |
| [Graph encoding](Graph-Encoding) | concept | The mark matrix of ETIA and Tetrad: G[i, j] is the mark at j on the edge i - j (0 none, 1 circle, 2 arrowhead, 3 tail). |  | draft | ❌ |
| [Graph metrics](Graph-Metrics) | procedure | Measures of the difference between an estimated graph and the correct graph, for example the structural Hamming distance. | done (inc. 1) | draft | ❌ |
| [Structural causal model](Structural-Causal-Model) | concept | A set of equations, one per variable, that give each variable as a function of its parents and an independent noise term. |  | draft | ❌ |
<!-- /members -->

## Relations to other families

- Each search family gives one of the graph types of this page: [[Family-Constraint-Based]] and [[Family-Score-Based]] give CPDAGs and PAGs, [[Family-Continuous-Optimization]] gives weighted DAGs.
- [[Family-CI-Tests]]: a correct CI test gives the d-separations of the graph, under the causal Markov condition and faithfulness.

## References

- Spirtes, P., Glymour, C. and Scheines, R. (2000). *Causation, Prediction, and Search*, 2nd edition. MIT Press.
- Pearl, J. (2009). *Causality: Models, Reasoning, and Inference*, 2nd edition. Cambridge University Press.
- Zhang, J. (2008b). Causal reasoning with ancestral graphs. *Journal of Machine Learning Research* 9: 1437–1474. [JMLR](https://jmlr.org/papers/v9/zhang08a.html)
