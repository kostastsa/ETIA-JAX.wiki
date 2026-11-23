<!-- meta
title: Causal DAG
kind: concept
text: draft
-->

<sub>Tags: concept · [Foundations](Foundations) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

A directed acyclic graph in which an edge X -> Y means that X is a direct cause of Y relative to the set of variables.

## Description

A **causal DAG** $G = (V, E)$ has one node for each variable in $V$. The edge $X \to Y$ is in $E$ if and only if X is a direct cause of Y relative to $V$ (Spirtes et al. 2000, Section 3.2, pp. 21–22). "Relative to $V$" is important: when a variable of a causal chain is not in $V$, the graph shows the chain as one direct edge.

The graph has no directed cycle. Thus the variables have at least one causal order, in which each cause comes before its effects.

A causal DAG has two uses:

- **Probabilistic.** With the [[Causal-Markov-Condition]], the graph gives the conditional independences of the distribution: each variable is independent of its non-descendants given its parents. [[d-separation]] reads all these independences from the graph.
- **Causal.** An intervention on X removes the edges into X and keeps the other mechanisms. The graph thus tells which distributions change after an intervention ([[Do-Calculus]]).

A causal DAG is the graph of a [[Structural-Causal-Model]] with independent noise terms (a Markovian model).

**Words for paths.** A *path* is a sequence of distinct nodes in which each pair of neighbors is adjacent. A *directed path* follows the direction of the edges. X is an *ancestor* of Y when a directed path goes from X to Y. On a path, Y is a *collider* when both edges point into Y ($X \to Y \leftarrow W$). A collider is *unshielded* when its two neighbors are not adjacent.

## Properties

- **Factorization.** A distribution that satisfies the causal Markov condition for $G$ factorizes as $P(v) = \prod_{X \in V} P(x \mid \mathrm{pa}_G(X))$ (Pearl 2009, Theorem 1.4.1, p. 30).
- **Limits of data.** Observational data alone cannot always give the direction of an edge. Different DAGs can imply the same independences ([[Markov-Equivalence]]). A search thus finds a [[CPDAG]], not one DAG.
- **Latent variables.** When some common causes are not measured, the DAG over the measured variables is not a correct causal graph. A [[MAG]] or a [[PAG]] represents this case.

## References

- Spirtes, P., Glymour, C. and Scheines, R. (2000). *Causation, Prediction, and Search*, 2nd edition. MIT Press.
- Pearl, J. (2009). *Causality: Models, Reasoning, and Inference*, 2nd edition. Cambridge University Press.

## See also

[[Structural-Causal-Model]] · [[d-separation]] · [[Causal-Markov-Condition]] · [[CPDAG]] · [[MAG]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
