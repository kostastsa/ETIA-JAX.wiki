<!-- meta
title: CMIknn
kind: CI test
group: Nonparametric
jax: done (increment 2, `etia_jax.ci`)
text: draft
-->

<sub>Tags: CI test · [Conditional independence tests](Family-CI-Tests) · Nonparametric · ETIA-JAX: done (increment 2) · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

A test of zero conditional mutual information with a k-nearest-neighbor estimator and a local permutation null (tigramite).

## Assumptions

- Continuous variables (ties break the nearest-neighbor estimator).
- For the permutation null: X can be exchanged among rows with similar values of Z.

## Description

The statistic is an estimate of the conditional mutual information $I(X; Y \mid Z)$. The estimator of Frenzel and Pompe (2007) uses nearest neighbors in the max-norm (Runge 2018, Equation 5, p. 939):

$$
\hat I(X; Y \mid Z) = \psi(k) + \frac{1}{n} \sum_{i=1}^{n} \bigl[\psi(k_Z^i) - \psi(k_{XZ}^i) - \psi(k_{YZ}^i)\bigr].
$$

Here $\psi$ is the digamma function. For each row i, $\varepsilon_i$ is the distance to the k-th nearest neighbor in the joint space of (X, Y, Z). The numbers $k_Z^i$, $k_{XZ}^i$, $k_{YZ}^i$ count the points closer than $\varepsilon_i$ in the subspaces. The samples are first rank-transformed in each dimension (Runge 2018, p. 940).

**Null distribution.** A local permutation keeps the dependence of X on Z. Each $x_i$ is replaced by the value of one of its $k_{\text{perm}}$ nearest neighbors in the Z subspace, without replacement where possible (Runge 2018, Algorithm 1, p. 941).

## Pseudo-code

```text
Input:  data, indices x, y, set Z, k, k_perm, number of permutations B
Output: statistic, p-value

1  rank-transform each column
2  I0 <- kNN estimate of CMI(x; y | Z) with k neighbors (max-norm)
3  for b in 1..B:
4      x_b <- for each row, x of a random unused one of its k_perm nearest neighbors in Z
5      I_b <- kNN estimate of CMI(x_b; y | Z)
6  return I0, (1 + #{b : I_b >= I0}) / (1 + B)
```

## Properties

- The estimator makes almost no assumption on the form of the dependence.
- The cost is high: nearest-neighbor searches for each query and each permutation.
- The parameter k controls the bias and the variance. A large k smooths the dependence (Runge 2018, p. 940).

## In ETIA-JAX

**Status:** done (increment 2). Code: `etia_jax.ci`.

- **Call.** `etia_jax.ci.CMIknn(X).test(x, y, Z)`. The code works on dense n × n distance matrices, which fit the GPU.
- **ETIA setting.** ETIA uses `significance='fixed_thres'`: X and Y are dependent if and only if the CMI estimate is larger than alpha. ETIA-JAX gives the same statistic as tigramite 5.2. A local shuffle test is also available (approximate) (README, increment 2).

## References

- Runge, J. (2018). Conditional independence testing based on a nearest-neighbor estimator of conditional mutual information. In *Proceedings of the 21st International Conference on Artificial Intelligence and Statistics (AISTATS)*, PMLR 84: 938–947. [PMLR](https://proceedings.mlr.press/v84/runge18a.html)
- Frenzel, S. and Pompe, B. (2007). Partial mutual information for coupling analysis of multivariate time series. *Physical Review Letters* 99: 204101. [doi:10.1103/PhysRevLett.99.204101](https://doi.org/10.1103/PhysRevLett.99.204101)
- Runge, J. and contributors. *Tigramite: causal inference and causal discovery for time series* (Python package), version 5.2. [GitHub](https://github.com/jakobrunge/tigramite)

## See also

[[CMIsymb]] · [[GPDC]] · [[KCI]] · [[PCMCI]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
