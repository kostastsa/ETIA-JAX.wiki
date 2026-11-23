<!-- meta
title: SAM
kind: algorithm
jax: in progress (increment 7, `etia_jax.search.sam.sam`)
text: draft
-->

<sub>Tags: algorithm · [Continuous optimization](Family-Continuous-Optimization) · ETIA-JAX: in progress (increment 7) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

Structural agnostic modeling: adversarial training of one generator per variable with a sparse and acyclic graph.

## Assumptions

- A functional causal model $X_j = f_j(X_{\mathrm{Pa}(j)}, E_j)$ with independent noise, without latent confounders.

## Description

SAM learns a causal graph with an adversarial game (Kalainathan et al. 2022):

- **Generators.** One neural network $f_j$ per variable generates $X_j$ from noise and from the other variables. A learned binary filter (a mask) selects the inputs of each generator. The masks define the graph.
- **Discriminator.** A shared discriminator tries to tell the real data from data where one variable is replaced by its generated value.
- **Criterion.** The loss combines the adversarial term (distribution estimation), a sparsity penalty on the masks, and an acyclicity penalty on the graph. The acyclicity penalty comes from [[NOTEARS]] (Kalainathan et al. 2022, Section 4).

The masks are sampled with a Gumbel-softmax relaxation, so stochastic gradient descent can train them. SAM uses both conditional independences and distributional asymmetries (Kalainathan et al. 2022, abstract).

## Pseudo-code

```text
Input:  data X, epochs (train, test), lambda_sparse, lambda_dag, number of runs
Output: averaged edge weights

1  for each run (in parallel):
2      initialize generators f_j, masks, discriminator T
3      for each epoch:
4          sample masks;  generate X_hat_j = f_j(mask_j * X, noise) for each j
5          update T to separate X from the data with one generated column
6          update f_j and masks: fool T + lambda_sparse |masks| + lambda_dag h(masks)
7      in the test epochs, average the mask probabilities
8  return the mean of the runs
```

## Properties

- SAM can model nonlinear relations and non-Gaussian noise.
- The training is slow and random. Results vary between runs, so SAM averages several runs.

## In ETIA-JAX

**Status:** in progress (increment 7). Code: `etia_jax.search.sam.sam`.

- **Call.** `etia_jax.search.sam.sam(X, ...)`. ETIA calls `SAM` of cdt 0.6.0 (torch). ETIA-JAX copies `run_SAM` step by step. The 8 runs of cdt are one `vmap`, and the epochs are one `lax.scan` (README, increment 7).
- **Agreement with ETIA.** SAM is random, so the tests compare the AUROC against the correct DAG on 6 datasets. The mean AUROC is 0.877 for ETIA and 0.856 for ETIA-JAX (README, increment 7).
- **Speed.** With the defaults of ETIA (3000 and 1000 epochs, 10 variables, 500 rows), cdt takes 21 minutes and ETIA-JAX takes 12 seconds on the GPU.
- **ETIA and cdt behavior (kept only in `etia_compat` mode).** cdt divides the sum over the test batches by the number of test epochs only. Thus the values can exceed 1. ETIA writes all edges of the result, so the graph is a complete DAG. cdt reads the wrong skeleton column for mixed data. The default mode gives values in [0, 1] and the DAG of the values above 0.5 (README, increment 7).

## References

- Kalainathan, D., Goudet, O., Guyon, I., Lopez-Paz, D. and Sebag, M. (2022). Structural agnostic modeling: adversarial learning of causal graphs. *Journal of Machine Learning Research* 23(219): 1–62. [JMLR](https://jmlr.org/papers/v23/19-529.html)

## See also

[[NOTEARS]] · [[ANM]] · [[Graph-Metrics]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
