<!-- meta
title: Instrumental variables
kind: concept
text: draft
-->

<sub>Tags: concept · [Causal inference](Family-Causal-Inference) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

Estimation of a causal effect with a variable that changes the treatment but has no other path to the outcome.

## Description

When an unmeasured confounder U affects both a treatment X and an outcome Y, no adjustment set exists. An **instrumental variable** Z can still give the effect if:

1. Z is associated with X (relevance),
2. Z affects Y only through X (exclusion restriction),
3. Z shares no common cause with Y (independence).

In the graph: $Z \to X \to Y$, $X \leftarrow U \to Y$, and no other path between Z and Y.

**Linear case.** In a linear model, the effect of X on Y is the ratio

$$
\beta = \frac{\mathrm{cov}(Z, Y)}{\mathrm{cov}(Z, X)}.
$$

This is the instrumental variable formula (Pearl 2009, p. 90). In nonparametric models, an instrument in general gives only bounds on the effect (Pearl 2009, Section 8.2, p. 262).

## Properties

- A weak instrument (small $\mathrm{cov}(Z, X)$) gives an estimate with a large variance.
- The exclusion restriction cannot be tested from the data alone. It must come from knowledge of the domain.

## References

- Pearl, J. (2009). *Causality: Models, Reasoning, and Inference*, 2nd edition. Cambridge University Press.

## See also

[[Adjustment-Sets]] · [[Do-Calculus]] · [[Causal-Sufficiency]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
