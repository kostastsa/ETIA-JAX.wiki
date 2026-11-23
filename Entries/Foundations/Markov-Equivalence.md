<!-- meta
title: Markov equivalence
kind: concept
group: Equivalence classes
text: draft
-->

<sub>Tags: concept · [Foundations](Foundations) · Equivalence classes · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

Two graphs are Markov equivalent when they imply the same conditional independences.

## Description

Two DAGs $G_1$ and $G_2$ over the same variables are **Markov equivalent** (also: observationally equivalent, faithfully indistinguishable) when they imply the same set of [[d-separation]] relations. Under the [[Causal-Markov-Condition]] and [[Faithfulness]], data without interventions cannot separate them.

**Characterization (Verma and Pearl).** Two DAGs are Markov equivalent if and only if they have the same skeleton and the same unshielded colliders ("v-structures": $X \to Y \leftarrow W$ with X and W not adjacent) (Verma and Pearl 1990, Pearl 2009, Theorem 1.2.8, p. 19, and Spirtes et al. 2000, Theorem 4.2, p. 61).

**Example.** The chains $X \to Y \to W$ and $X \leftarrow Y \leftarrow W$ and the fork $X \leftarrow Y \to W$ are equivalent: all three imply only $X \perp W \mid Y$. The collider $X \to Y \leftarrow W$ is not equivalent to them, because it implies $X \perp W$ and $X \not\perp W \mid Y$.

**Transformational characterization (Chickering).** Two equivalent DAGs are connected by a sequence of reversals of *covered* edges. An edge $X \to Y$ is covered when $\mathrm{pa}(Y) = \mathrm{pa}(X) \cup \{X\}$. Each graph of the sequence is in the same class (Chickering 1995, Definition 2 and Lemma 1, p. 88, and Theorem 2, p. 89).

**Representation of a class.** A [[CPDAG]] represents the class of a DAG. It keeps the edges that all members orient in the same direction, and it makes the other edges undirected.

**With latent variables.** For [[MAG]]s, the same skeleton and the same unshielded colliders are not enough: the colliders on discriminating paths must also agree. A [[PAG]] represents the class of a MAG (Zhang 2008b, Definition 3, p. 1444).

## Properties

- Score-equivalent scores, for example BIC and [[BDeu]], give the same score to equivalent DAGs. Thus a score-based search such as [[FGES]] searches over classes.
- The number of DAGs in one class can grow exponentially with the number of undirected edges of its CPDAG.

## References

- Verma, T. and Pearl, J. (1990). Equivalence and synthesis of causal models. In *Proceedings of the 6th Conference on Uncertainty in Artificial Intelligence (UAI)*, 220–227. [arXiv:1304.1108](https://arxiv.org/abs/1304.1108)
- Chickering, D. M. (1995). A transformational characterization of equivalent Bayesian network structures. In *Proceedings of the 11th Conference on Uncertainty in Artificial Intelligence (UAI)*, 87–98. [arXiv:1302.4938](https://arxiv.org/abs/1302.4938)
- Pearl, J. (2009). *Causality: Models, Reasoning, and Inference*, 2nd edition. Cambridge University Press.
- Spirtes, P., Glymour, C. and Scheines, R. (2000). *Causation, Prediction, and Search*, 2nd edition. MIT Press.
- Zhang, J. (2008b). Causal reasoning with ancestral graphs. *Journal of Machine Learning Research* 9: 1437–1474. [JMLR](https://jmlr.org/papers/v9/zhang08a.html)

## See also

[[CPDAG]] · [[PAG]] · [[d-separation]] · [[Faithfulness]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
