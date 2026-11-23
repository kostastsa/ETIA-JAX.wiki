<!-- meta
title: Faithfulness
kind: concept
group: Assumptions
text: draft
-->

<sub>Tags: concept · [Foundations](Foundations) · Assumptions · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

The assumption that each conditional independence in the distribution follows from d-separation in the causal graph.

## Description

$G$ and $P$ satisfy the **faithfulness condition** under this condition: the [[Causal-Markov-Condition]] for $G$ entails each conditional independence that is true in $P$ (Spirtes et al. 2000, Section 3.4.3, p. 31). With the Markov condition, this gives an exact correspondence:

$$
X \perp Y \mid Z \text{ in } P
\iff
X, Y \text{ d-separated given } Z \text{ in } G.
$$

Pearl calls the same assumption **stability**: the distribution contains no independence that a change of the parameters can destroy (Pearl 2009, Definition 2.4.1, p. 48).

**Example of a violation.** In the linear model $X \to Y$, $X \to W \to Y$, the direct effect and the indirect effect can cancel exactly. Then $X \perp Y$, although the graph has two paths between X and Y. A search that trusts this independence removes the edge $X - Y$.

## Properties

- **Violations are rare in a precise sense.** Take a linear model with a DAG $G$. Some values of the coefficients and variances give a distribution that is not faithful to $G$. This set of values has Lebesgue measure zero (Spirtes et al. 2000, Theorem 3.2, p. 41).
- **Near violations are not rare.** With finite data, a dependence that is weak but not zero looks like an independence. Kalisch and Bühlmann need a strong form of faithfulness (partial correlations bounded away from zero) in their consistency proof for PC (Kalisch and Bühlmann 2007).
- **Weaker forms.** Ramsey, Zhang and Spirtes split faithfulness in two parts (Ramsey et al. 2006, Section 2, p. 402):
  - *Adjacency-faithfulness*: if X and Y are adjacent in $G$, they are dependent given each set of other variables. The skeleton step of PC uses only this part.
  - *Orientation-faithfulness*: the independences of an unshielded triple tell correctly if it is a collider.
  [[CPC]] is correct under adjacency-faithfulness alone. When the orientation part fails, CPC marks the triple as ambiguous.

## References

- Spirtes, P., Glymour, C. and Scheines, R. (2000). *Causation, Prediction, and Search*, 2nd edition. MIT Press.
- Pearl, J. (2009). *Causality: Models, Reasoning, and Inference*, 2nd edition. Cambridge University Press.
- Ramsey, J., Zhang, J. and Spirtes, P. (2006). Adjacency-faithfulness and conservative causal inference. In *Proceedings of the 22nd Conference on Uncertainty in Artificial Intelligence (UAI)*, 401–408. [arXiv:1206.6843](https://arxiv.org/abs/1206.6843)
- Kalisch, M. and Bühlmann, P. (2007). Estimating high-dimensional directed acyclic graphs with the PC-algorithm. *Journal of Machine Learning Research* 8: 613–636. [JMLR](https://jmlr.org/papers/v8/kalisch07a.html)

## See also

[[Causal-Markov-Condition]] · [[d-separation]] · [[CPC]] · [[PC]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
