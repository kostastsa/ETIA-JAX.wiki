<!-- meta
title: GFCI
kind: algorithm
jax: done (increment 5, `etia_jax.search.gfci.gfci`)
text: draft
-->

<sub>Tags: algorithm · [Hybrid search](Family-Hybrid) · ETIA-JAX: done (increment 5) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

Greedy FCI: FGES gives the first skeleton and colliders, then the FCI steps make a PAG.

## Assumptions

- The [[Causal-Markov-Condition]] and [[Faithfulness]]. Latent confounders can exist. GFCI does not need [[Causal-Sufficiency]].
- A consistent score and a correct CI test.

## Description

GES is fast and accurate but assumes no latent confounders. FCI permits latent confounders but is less accurate on small samples. GFCI combines the two (Ogarrio et al. 2016, Algorithm 1, p. 373):

1. Run [[FGES]] and keep its pattern PAT.
2. **A'.** Make an undirected graph Q with the adjacencies of PAT.
3. **B.** Remove an edge X − Y of Q when a subset of the adjacent nodes of X or of Y makes X and Y independent.
4. **C'.** Orient an unshielded triple of Q as $X \circ\!\!\to Y \leftarrow\!\!\circ\, Z$ in two cases:
   - it is an unshielded collider in PAT, or
   - it is shielded in PAT, and the separating set of X and Z does not contain Y.
5. **D.** The Possible-D-SEP step of FCI.
6. **E, F'.** Remove the orientations, then repeat the collider rule of C'.
7. **G.** The orientation rules of FCI.

When an orientation rule needs a separating set for a pair that FGES did not connect, GFCI searches for one at that time.

## Pseudo-code

```text
Input:  score S, CI test ci, level alpha
Output: PAG

1  PAT <- FGES(S)
2  Q <- undirected graph with the adjacencies of PAT
3  for each edge X - Y of Q:  remove it if ci shows X _||_ Y | M, M subset of adj(X) or adj(Y)
4  orient colliders: unshielded in PAT, or shielded in PAT with Y not in sep(X, Z)
5  Possible-D-SEP step of FCI;  unorient all edges
6  orient colliders again with the rule of step 4
7  apply the FCI orientation rules (R1 to R4, R8 to R10)
8  return Q
```

## Properties

- **Correctness.** In the large sample limit, each adjacency of the true PAG is also an adjacency of the FGES pattern (Ogarrio et al. 2016, Lemma 3, pp. 373–374). With this, GFCI is asymptotically correct.
- **Accuracy.** Ogarrio et al. report that GFCI is more accurate than FCI and RFCI on small samples.

## In ETIA-JAX

**Status:** done (increment 5). Code: `etia_jax.search.gfci.gfci`.

- **Call.** `etia_jax.search.gfci.gfci(ci, score, alpha)` returns a PAG.
- **Default mode.** The algorithm of Ogarrio et al. (2016), with the Possible-D-SEP step of FCI and the rules of Zhang. With d-separation tests and a d-separation score, GFCI gives the correct PAG (README, increment 5).
- **Agreement with ETIA.** The graph after FGES, the edge removal and the collider rule is the same as in Tetrad in all 162 searches. The final PAG is one of the possible PAGs of Tetrad in all 162 searches (Tetrad runs R4 in parallel) (README, increment 5).
- **Speed.** GFCI of ETIA-JAX is faster than Tetrad on 20 to 50 variables, because the CI tests run in batches. For example, it takes 0.29 s against 2.15 s on 30 variables.
- **Tetrad defects (kept only in `tetrad_compat` mode).** The separating sets come from `SepsetsMinP`. GFCI has no Possible-D-SEP step. Its collider rule also removes some edges (README, increment 5).

## References

- Ogarrio, J. M., Spirtes, P. and Ramsey, J. (2016). A hybrid causal search algorithm for latent variable models. In *Proceedings of the 8th International Conference on Probabilistic Graphical Models (PGM)*, PMLR 52: 368–379. [PMLR](https://proceedings.mlr.press/v52/ogarrio16.html)
- Chickering, D. M. (2002). Optimal structure identification with greedy search. *Journal of Machine Learning Research* 3: 507–554. [JMLR](https://jmlr.org/papers/v3/chickering02b.html)
- Spirtes, P., Meek, C. and Richardson, T. (1995). Causal inference in the presence of latent variables and selection bias. In *Proceedings of the 11th Conference on Uncertainty in Artificial Intelligence (UAI)*, 499–506. [arXiv:1302.4983](https://arxiv.org/abs/1302.4983)

## See also

[[FGES]] · [[FCI]] · [[SVAR-GFCI]] · [[Family-Hybrid]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
