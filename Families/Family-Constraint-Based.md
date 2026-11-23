# Family: Constraint-based search

## Summary

Searches that find a skeleton with conditional independence tests, then orient the edges with rules. PC and CPC give a CPDAG. The FCI family gives a PAG and permits latent confounders.

## Shared structure

All members have the same three parts.

1. **Skeleton.** Remove each edge X - Y when a CI test accepts $X \perp Y \mid S$ for a set S. Keep S as the separating set. The search for S uses the adjacent nodes first ([[FAS]]). The FCI family also uses the Possible-D-SEP sets.
2. **Colliders.** For an unshielded triple X - Y - W, the separating set of X and W decides if Y is a collider. The members use different rules for this decision:

   | Rule | Members | Y is a collider when |
   |---|---|---|
   | Standard | [[PC]], [[FCI]], [[RFCI]] | Y is not in the first separating set that the skeleton step found |
   | Conservative | [[CPC]], [[CFCI]] | Y is in no separating set in the adjacent nodes (ambiguous if some sets contain Y and others do not) |
   | Max-P | [[FCI-Max]] | Y is not in the separating set with the largest p-value |

3. **Propagation.** Rules orient more marks without new colliders and without cycles. A CPDAG uses the [[Meek-Rules]]. A PAG uses the [[Zhang-Orientation-Rules]].

The members are different on two questions:

- **Latent variables.** PC and CPC assume [[Causal-Sufficiency]] and give a [[CPDAG]]. FCI, RFCI, CFCI and FCI-Max permit latent confounders and selection bias, and give a [[PAG]].
- **Cost and information.** FCI tests Possible-D-SEP sets. RFCI omits this step. It is faster, but its output can contain more edges.

All members need a CI test (see [[Family-CI-Tests]]). With a d-separation oracle in place of the test, each member gives the correct graph (RFCI gives a sound graph). ETIA-JAX uses the oracle to test the default mode of each member.

## Members

The table comes from the status tables of the entries (`python3 _tools/wiki.py build`).

<!-- members -->
| Entry | Kind | Summary | In ETIA-JAX | Entry | Review |
|---|---|---|---|---|---|
| [[CFCI]] | algorithm | Conservative FCI: the conservative collider rule of CPC in FCI. | done (inc. 4) | stub | unchecked |
| [[CPC]] | algorithm | Conservative PC: orient a collider only when all the separating sets agree. | done (inc. 3) | stub | unchecked |
| [Fast adjacency search](FAS) | procedure | The skeleton step of PC: remove the edge X - Y when a CI test accepts X independent of Y given a subset of the adjacent nodes. | done (inc. 3) | stub | unchecked |
| [[FCI]] | algorithm | The fast causal inference algorithm. It finds a PAG and permits latent confounders and selection bias. | done (inc. 4) | draft | unchecked |
| [[FCI-Max]] | algorithm | FCI with the Max-P rule for the colliders. | done (inc. 4) | stub | unchecked |
| [[PC]] | algorithm | Find the skeleton with CI tests, orient the unshielded colliders, then apply the Meek rules. The output is a CPDAG. | done (inc. 3) | draft | unchecked |
| [[RFCI]] | algorithm | Really fast causal inference: an FCI variant without the Possible-D-SEP step. | done (inc. 4) | stub | unchecked |
<!-- /members -->

## Relations to other families

- [[Family-Hybrid]]: [[GFCI]] replaces the skeleton step of FCI with [[FGES]].
- [[Family-Time-Series]]: [[SVAR-FCI]], [[PCMCI]] and [[LPCMCI]] adapt these steps to lagged variables.
- [[Family-Score-Based]]: score-based searches find the same equivalence classes without CI tests.
- [[Family-Feature-Selection]]: the skeleton step is similar to the search for a [[Markov-Blanket]].

## References

- Spirtes, P., Glymour, C. and Scheines, R. (2000). *Causation, Prediction, and Search*, 2nd edition. MIT Press.
- Colombo, D. and Maathuis, M. H. (2014). Order-independent constraint-based causal structure learning. *Journal of Machine Learning Research* 15: 3921–3962. [JMLR](https://jmlr.org/papers/v15/colombo14a.html)
- Ramsey, J., Zhang, J. and Spirtes, P. (2006). Adjacency-faithfulness and conservative causal inference. In *Proceedings of the 22nd Conference on Uncertainty in Artificial Intelligence (UAI)*, 401–408. [arXiv:1206.6843](https://arxiv.org/abs/1206.6843)
