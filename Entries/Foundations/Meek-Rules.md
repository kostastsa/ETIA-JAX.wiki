<!-- meta
title: Meek rules
kind: procedure
group: Orientation rules
jax: done (increment 3, `etia_jax.graphs.orientation.meek_rules`)
text: draft
-->

<sub>Tags: procedure · [Foundations](Foundations) · Orientation rules · ETIA-JAX: done (increment 3) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

Four rules that orient the undirected edges of a pattern so that no new collider and no directed cycle occurs.

## Description

After the colliders of a pattern are oriented, more edges can have only one possible direction. A direction is forced when the other direction gives a new unshielded collider or a directed cycle. Meek gives four rules for this step (Meek 1995, Figure 1, p. 405). The text below states them in words:

- **R1.** If $A \to B$, $B - C$, and A and C are not adjacent, orient $B \to C$. (Otherwise $A \to B \leftarrow C$ is a new collider.)
- **R2.** If $A \to B \to C$ and $A - C$, orient $A \to C$. (Otherwise there is a directed cycle.)
- **R3.** If $A - B$, $A - C \to B$, $A - D \to B$, and C and D are not adjacent, orient $A \to B$.
- **R4.** If $A - B$, $A - C$, $C \to D \to B$, A is adjacent to D, and C and B are not adjacent, orient $A \to B$. R4 is necessary only with background knowledge.

## Pseudo-code

```text
Input:  partially directed graph G (colliders oriented), use_r4
Output: G with all forced orientations

1  repeat
2      changed <- false
3      for each rule R in (R1, R2, R3) and also R4 if use_r4:
4          for each match of the left side of R in G:
5              orient the edge that R gives;  changed <- true
6  until not changed
7  return G
```

## Properties

- **Sound.** Each rule is sound: any other orientation gives a new unshielded collider or a directed cycle (Meek 1995, Theorem 2, p. 406).
- **Complete.** Applied to the pattern of a DAG, R1, R2 and R3 give the maximally oriented graph, that is, the [[CPDAG]] (Meek 1995, Theorem 3, p. 406).
- **With background knowledge.** R1 to R4, together with the orientations of the knowledge, give the maximally oriented graph for the knowledge (Meek 1995, Theorem 4, p. 406).
- **Finite data.** The input can contain conflicting orientations. The result then depends on the order of the rule applications.

## In ETIA-JAX

**Status:** done (increment 3). Code: `etia_jax.graphs.orientation.meek_rules`.

- **Call.** `etia_jax.graphs.orientation.meek_rules(G, use_r4=False)`.
- **Used by.** [[PC]], [[CPC]], [[FGES]] and the conversion `dag_to_cpdag`.
- **Tetrad mode.** In `tetrad_compat` mode, the searches use a copy of Tetrad `MeekRules`, which visits the edges in the order of the Java hash sets. With tier knowledge, Tetrad keeps R4 off (README, increment 6).

## References

- Meek, C. (1995). Causal inference and causal explanation with background knowledge. In *Proceedings of the 11th Conference on Uncertainty in Artificial Intelligence (UAI)*, 403–410. [arXiv:1302.4972](https://arxiv.org/abs/1302.4972)

**Not verified.** Meek gives the rules as diagrams (Figure 1). The text extract of the paper does not show the diagrams. Thus the word forms of R3 and R4 follow the usual statement of the rules, not a direct reading of the figure.

## See also

[[CPDAG]] · [[PC]] · [[Background-Knowledge]] · [[Zhang-Orientation-Rules]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
