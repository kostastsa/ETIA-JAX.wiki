# Family: Causal inference

## Summary

Methods that use a causal graph to answer causal questions: paths, adjustment sets, effect estimation and edge confidence (the CRV module of ETIA).

## Shared structure

This section is not written yet.

## Members

The table comes from the status tables of the entries (`python3 _tools/wiki.py build`).

<!-- members -->
| Entry | Kind | Summary | In ETIA-JAX | Entry | Review |
|---|---|---|---|---|---|
| [Adjustment sets](Adjustment-Sets) | concept | Sets of covariates that give an unbiased estimate of a causal effect by adjustment (back-door and generalized criteria). | planned (inc. 10) | stub | unchecked |
| [Bootstrap edge confidence](Bootstrap-Edge-Confidence) | procedure | The frequency of each edge and mark over bootstrap samples, as a confidence measure. | planned (inc. 10) | stub | unchecked |
| [Do-calculus](Do-Calculus) | concept | Three rules that transform expressions with the do operator into expressions of observational distributions. | no | stub | unchecked |
| [[IDA]] | algorithm | Intervention calculus when the DAG is absent: a set of possible effects, one for each DAG in the CPDAG. | no | stub | unchecked |
| [Instrumental variables](Instrumental-Variables) | concept | Estimation of a causal effect with a variable that changes the treatment but has no other path to the outcome. | no | stub | unchecked |
| [Path queries](Path-Queries) | procedure | Queries for directed, bidirected and possibly directed paths between variables in a DAG, CPDAG, MAG or PAG. | planned (inc. 10) | stub | unchecked |
<!-- /members -->

## Relations to other families

This section is not written yet.

## References
