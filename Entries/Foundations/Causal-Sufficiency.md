<!-- meta
title: Causal sufficiency
kind: concept
group: Assumptions
text: draft
-->

<sub>Tags: concept · [Foundations](Foundations) · Assumptions · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

The assumption that no unmeasured variable is a common cause of two measured variables.

## Description

Take a set $V$ of variables and a population. $V$ is **causally sufficient** when each common cause of two or more variables in $V$ satisfies one of these conditions (Spirtes et al. 2000, Section 3.2, p. 22).

- it is also in $V$, or
- it has the same value for all units of the population.

When the measured variables are causally sufficient, the causal graph over them is a [[Causal-DAG]], and the [[Causal-Markov-Condition]] holds for it. When they are not, a latent common cause L of X and Y ($X \leftarrow L \to Y$) makes X and Y dependent given every set of measured variables. Then no DAG over the measured variables represents the independences correctly, and a search that assumes sufficiency can give wrong edges.

**Searches by assumption.**

| Assumes causal sufficiency | Does not assume it |
|---|---|
| [[PC]], [[CPC]], [[FGES]], [[PCMCI]], [[PCMCI-Plus]], [[NOTEARS]] | [[FCI]], [[RFCI]], [[CFCI]], [[FCI-Max]], [[GFCI]], [[SVAR-FCI]], [[LPCMCI]] |

The searches of the second column give a [[PAG]]. A PAG represents the class of [[MAG]]s, which keep the independences of the measured variables after the latent variables are removed.

## Properties

- Causal sufficiency is a property of the set of variables, not of the data. Thus a test cannot confirm it from the data alone.
- Adding a variable to a set can break causal sufficiency (the new variable can share a latent cause with an old one).

## References

- Spirtes, P., Glymour, C. and Scheines, R. (2000). *Causation, Prediction, and Search*, 2nd edition. MIT Press.

## See also

[[Causal-Markov-Condition]] · [[MAG]] · [[PAG]] · [[FCI]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
