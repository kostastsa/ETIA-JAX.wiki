<!-- meta
title: Do-calculus
kind: concept
text: draft
-->

<sub>Tags: concept · [Causal inference](Family-Causal-Inference) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

Three rules that transform expressions with the do operator into expressions of observational distributions.

## Description

The **do operator** $\mathrm{do}(X = x)$ (written $\hat x$ by Pearl) sets X to x by an intervention. The **do-calculus** has three rules. Each rule applies when a d-separation holds in a modified graph. Let G be the causal DAG. $G_{\overline{X}}$ is G without the edges into X, and $G_{\underline{Z}}$ is G without the edges out of Z. For disjoint sets X, Y, Z, W (Pearl 2009, Theorem 3.4.1, p. 85):

- **Rule 1 (insertion or deletion of observations):** $P(y \mid \hat x, z, w) = P(y \mid \hat x, w)$ if $(Y \perp Z \mid X, W)$ in $G_{\overline{X}}$.
- **Rule 2 (action and observation exchange):** $P(y \mid \hat x, \hat z, w) = P(y \mid \hat x, z, w)$ if $(Y \perp Z \mid X, W)$ in $G_{\overline{X}\underline{Z}}$.
- **Rule 3 (insertion or deletion of actions):** $P(y \mid \hat x, \hat z, w) = P(y \mid \hat x, w)$ if $(Y \perp Z \mid X, W)$ in $G_{\overline{X}, \overline{Z(W)}}$, where $Z(W)$ is the set of Z-nodes that are not ancestors of any W-node in $G_{\overline{X}}$.

A causal effect $P(y \mid \hat x)$ is **identifiable** if a sequence of these rules removes all do operators from it. The back-door adjustment formula ([[Adjustment-Sets]]) is one result of the rules.

## Properties

- The rules are sound. Later work showed that they are also complete for the identification of causal effects from a known DAG with latent variables.
- The rules need a known causal DAG. With a [[CPDAG]] or a [[PAG]] from data, the effect may be identifiable only in some members of the class ([[IDA]]).

## References

- Pearl, J. (2009). *Causality: Models, Reasoning, and Inference*, 2nd edition. Cambridge University Press.

**Not verified.** The completeness of the do-calculus (Huang and Valtorta 2006, Shpitser and Pearl 2006) is from memory. These papers are not in the corpus.

## See also

[[Adjustment-Sets]] · [[Structural-Causal-Model]] · [[d-separation]] · [[IDA]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
