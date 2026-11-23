<!-- meta
title: Causal Markov condition
kind: concept
group: Assumptions
text: draft
-->

<sub>Tags: concept · [Foundations](Foundations) · Assumptions · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

The assumption that each variable is independent of its non-descendants given its parents in the causal DAG.

## Description

Let $G$ be the causal graph over a set $V$ of variables, and $P$ the distribution that the causal structure generates. $G$ and $P$ satisfy the **causal Markov condition** if and only if, for each $W \in V$, $W$ is independent of $V \setminus (\mathrm{Descendants}(W) \cup \mathrm{Parents}(W))$ given $\mathrm{Parents}(W)$ (Spirtes et al. 2000, Section 3.4.1, p. 29).

Equivalent forms, for a DAG:

- **Factorization:** $P(v) = \prod_{X \in V} P(x \mid \mathrm{pa}(X))$.
- **Global form:** if X and Y are [[d-separated|d-separation]] given Z in $G$, then $X \perp Y \mid Z$ in $P$.

**Why it holds.** Take a [[Structural-Causal-Model]] without cycles and with mutually independent noise terms (a Markovian model). The distribution of its endogenous variables always satisfies the condition (Pearl 2009, Theorem 1.4.1, p. 30).

**When it fails.** The condition is about the full causal graph. It can fail for a graph over a subset of the variables:

- A latent common cause of two measured variables makes them dependent given their measured parents. Thus a set of variables without [[Causal-Sufficiency]] needs a [[MAG]] in place of a DAG.
- Selection of the units on a common effect (selection bias) makes its causes dependent.
- A mixture of populations with different causal structures can give a dependence that no single DAG explains.

## Properties

- The causal Markov condition gives the direction "graph → independence". [[Faithfulness]] gives the opposite direction. A constraint-based search needs both.
- The **causal minimality condition** is weaker than faithfulness: no proper subgraph of $G$ satisfies the Markov condition with $P$ (Spirtes et al. 2000, Section 3.4.2, pp. 30–31). Markov and faithfulness together imply minimality.

## References

- Spirtes, P., Glymour, C. and Scheines, R. (2000). *Causation, Prediction, and Search*, 2nd edition. MIT Press.
- Pearl, J. (2009). *Causality: Models, Reasoning, and Inference*, 2nd edition. Cambridge University Press.

## See also

[[Faithfulness]] · [[Causal-Sufficiency]] · [[d-separation]] · [[Causal-DAG]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
