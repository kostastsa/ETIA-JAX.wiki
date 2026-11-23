# Family: Foundations

## Summary

The graphical and probabilistic concepts that all the other families use: causal graphs, separation, equivalence classes and orientation rules.

## Shared structure

This section is not written yet.

## Members

The table comes from the status tables of the entries (`python3 _tools/wiki.py build`).

<!-- members -->
### Assumptions

| Entry | Kind | Summary | In ETIA-JAX | Entry | Review |
|---|---|---|---|---|---|
| [Causal Markov condition](Causal-Markov-Condition) | concept | The assumption that each variable is independent of its non-descendants given its parents in the causal DAG. | n/a | stub | unchecked |
| [Causal sufficiency](Causal-Sufficiency) | concept | The assumption that no unmeasured variable is a common cause of two measured variables. | n/a | stub | unchecked |
| [[Faithfulness]] | concept | The assumption that each conditional independence in the distribution follows from d-separation in the causal graph. | n/a | stub | unchecked |

### Equivalence classes

| Entry | Kind | Summary | In ETIA-JAX | Entry | Review |
|---|---|---|---|---|---|
| [[CPDAG]] | concept | The graph that represents a Markov equivalence class of DAGs: an edge is directed when all DAGs in the class agree on its direction. | done (inc. 1) | stub | unchecked |
| [[MAG]] | concept | A maximal ancestral graph: the marginal of a DAG over the observed variables when latent and selection variables can exist. | done (inc. 1) | stub | unchecked |
| [Markov equivalence](Markov-Equivalence) | concept | Two graphs are Markov equivalent when they imply the same conditional independences. | n/a | stub | unchecked |
| [[PAG]] | concept | The graph that represents a Markov equivalence class of MAGs. A circle mark means that the class contains both marks. | done (inc. 1) | stub | unchecked |

### Orientation rules

| Entry | Kind | Summary | In ETIA-JAX | Entry | Review |
|---|---|---|---|---|---|
| [Discriminating path](Discriminating-Path) | concept | A path that decides whether a node is a collider on it. Rule R4 of FCI uses it. | done (inc. 4) | stub | unchecked |
| [Meek rules](Meek-Rules) | concept | Four rules that orient the undirected edges of a pattern so that no new collider and no directed cycle occurs. | done (inc. 3) | stub | unchecked |
| [Zhang orientation rules](Zhang-Orientation-Rules) | concept | The rules R0 to R10 that orient the marks of a PAG. With them, FCI is complete. | done (inc. 4) | stub | unchecked |

| Entry | Kind | Summary | In ETIA-JAX | Entry | Review |
|---|---|---|---|---|---|
| [Background knowledge](Background-Knowledge) | concept | Required and forbidden edges, and tiers (for example time steps), that a search must obey. | done (inc. 6) | stub | unchecked |
| [Causal DAG](Causal-DAG) | concept | A directed acyclic graph in which an edge X -> Y means that X is a direct cause of Y relative to the set of variables. | done (inc. 1) | stub | unchecked |
| [[d-separation]] | concept | A graphical criterion that tells which conditional independences a DAG implies. m-separation extends it to MAGs. | done (inc. 1) | stub | unchecked |
| [Graph encoding](Graph-Encoding) | concept | The mark matrix of ETIA and Tetrad: G[i, j] is the mark at j on the edge i - j (0 none, 1 circle, 2 arrowhead, 3 tail). | done (inc. 1) | stub | unchecked |
| [Graph metrics](Graph-Metrics) | concept | Measures of the difference between an estimated graph and the correct graph, for example the structural Hamming distance. | done (inc. 1) | stub | unchecked |
| [Structural causal model](Structural-Causal-Model) | concept | A set of equations, one per variable, that give each variable as a function of its parents and an independent noise term. | done (inc. 1) | stub | unchecked |
<!-- /members -->

## Relations to other families

This section is not written yet.

## References
