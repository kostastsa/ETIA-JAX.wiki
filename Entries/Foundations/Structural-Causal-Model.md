<!-- meta
title: Structural causal model
kind: concept
text: draft
-->

<sub>Tags: concept · [Foundations](Foundations) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

A set of equations, one per variable, that give each variable as a function of its parents and an independent noise term.

## Description

A **structural causal model** (SCM) has three parts (Pearl 2009, Definition 7.1.1, p. 203):

- a set $U$ of exogenous (background) variables, with a distribution $P(u)$,
- a set $V$ of endogenous variables,
- one function $f_i$ for each $V_i \in V$, with $v_i = f_i(\mathrm{pa}_i, u_i)$. The set $\mathrm{pa}_i \subseteq V \setminus \{V_i\}$ holds the parents of $V_i$.

The parents define the graph of the model: an edge $V_j \to V_i$ for each $V_j \in \mathrm{pa}_i$. When this graph has no cycle and the noise terms are mutually independent, the model is *Markovian*. Its graph is then a [[Causal-DAG]], and the joint distribution satisfies the [[Causal-Markov-Condition]] (Pearl 2009, Theorem 1.4.1, p. 30).

**Interventions.** The intervention $\mathrm{do}(X = x)$ replaces the equation of X by the constant x and keeps all other equations. The result is a new model with a new distribution. This operation defines causal effects, and the [[Do-Calculus]] computes them from the graph.

**Common forms.**

- *Linear Gaussian*: $X_i = \sum_{j \in \mathrm{pa}_i} w_{ji} X_j + \varepsilon_i$ with Gaussian $\varepsilon_i$. The [[FisherZ]] test and the [[SEM-BIC]] score assume this form.
- *Linear non-Gaussian*: the same equations with non-Gaussian noise. Then the DAG is identifiable ([[LiNGAM]]).
- *Additive noise*: $X_i = f_i(\mathrm{pa}_i) + \varepsilon_i$ with a nonlinear $f_i$ ([[ANM]]).

## Properties

- An SCM gives three levels of answers: the distribution of the data, the effects of interventions, and counterfactuals (Pearl 2009, Chapter 7).
- Different SCMs can give the same observational distribution. Thus the data alone do not fix the model without more assumptions.

ETIA-JAX has code for this concept: `etia_jax.data.scm`. It samples linear and nonlinear SCMs with continuous, discrete and mixed variables, as GenJAX generative functions. The tests and the demos use these data.

## References

- Pearl, J. (2009). *Causality: Models, Reasoning, and Inference*, 2nd edition. Cambridge University Press.

## See also

[[Causal-DAG]] · [[Do-Calculus]] · [[LiNGAM]] · [[ANM]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
