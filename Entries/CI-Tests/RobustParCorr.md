<!-- meta
title: RobustParCorr
kind: CI test
group: Gaussian
jax: done (increment 2, `etia_jax.ci.RobustParCorr`)
text: draft
-->

<sub>Tags: CI test · [Conditional independence tests](Family-CI-Tests) · Gaussian · ETIA-JAX: done (increment 2) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

ParCorr after a transform of each variable to normal scores (tigramite).

## Assumptions

- A nonparanormal (Gaussian copula) model: after a monotone transform of each variable, the variables are jointly Gaussian.
- Under this model, conditional independence is the same as zero partial correlation of the transformed variables.

## Description

RobustParCorr first transforms each variable to standard normal marginals with $\Phi^{-1} \circ \hat F$. Here $\hat F$ is the empirical distribution function of the variable and $\Phi^{-1}$ is the standard normal quantile function. Then it applies [[ParCorr]] to the transformed data (Tigramite 5.2, `RobustParCorr`).

The idea comes from nonparanormal graphical models (Liu et al. 2009). Harris and Drton show that the PC algorithm with rank-based correlations is consistent for such models in high dimensions (Harris and Drton 2013).

## Pseudo-code

```text
Input:  data X (n x p), indices x, y, set Z
Output: statistic, p-value

1  for each column j used in the query:
2      u_j <- ranks of X[:, j] / n, clipped away from 0 and 1
3      X'[:, j] <- Phi^{-1}(u_j)
4  return ParCorr(X', x, y, Z)
```

## Properties

- The test is invariant to monotone transforms of each variable. Thus outliers and skewed marginals have less effect than in [[ParCorr]].
- It still finds only dependence that is monotone after the transform.

## In ETIA-JAX

**Status:** done (increment 2). Code: `etia_jax.ci.RobustParCorr`.

- **Call.** `etia_jax.ci.RobustParCorr(X).test(x, y, Z)`. ETIA name: `RobustParCor`. The function `normal_scores` makes the transform.
- **Agreement with ETIA.** The p-values are the same as those of tigramite 5.2 (README, increment 2).

## References

- Runge, J. and contributors. *Tigramite: causal inference and causal discovery for time series* (Python package), version 5.2. [GitHub](https://github.com/jakobrunge/tigramite)
- Liu, H., Lafferty, J. and Wasserman, L. (2009). The nonparanormal: semiparametric estimation of high dimensional undirected graphs. *Journal of Machine Learning Research* 10: 2295–2328. [JMLR](https://jmlr.org/papers/v10/liu09a.html)
- Harris, N. and Drton, M. (2013). PC algorithm for nonparanormal graphical models. *Journal of Machine Learning Research* 14: 3365–3383. [JMLR](https://jmlr.org/papers/v14/harris13a.html)

## See also

[[ParCorr]] · [[FisherZ]] · [[ParCorrWLS]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
