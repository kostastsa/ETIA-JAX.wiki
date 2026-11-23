<!-- meta
title: IAMB
kind: algorithm
jax: no
text: draft
-->

<sub>Tags: algorithm · [Feature selection](Family-Feature-Selection) · ETIA-JAX: no · draft</sub>

❌ **Not reviewed.** A person did not check this entry yet. See the [review box](#review) at the end of the page.

## Summary

Incremental association Markov blanket: grow then shrink a candidate Markov blanket with CI tests.

## Assumptions

- Faithfulness and perfect CI tests for the guarantee.

## Description

IAMB finds the [[Markov-Blanket]] of a target T in two phases (Tsamardinos et al. 2003):

1. **Grow.** Start with an empty set. At each step, add the variable with the strongest association with T given the current set, if it is dependent on T given that set.
2. **Shrink.** Remove each variable that is independent of T given the rest of the set.

IAMB is a low-order polynomial algorithm that is sound under broad conditions, and it scales to data sets with thousands of variables (Tsamardinos et al. 2003). Its weakness is the sample size. The conditioning sets grow to the size of the Markov blanket, and the necessary sample grows exponentially with this size (Aliferis et al. 2010, p. 181).

## Pseudo-code

```text
Input:  data, target T, association measure assoc, CI test ci
Output: Markov blanket MB

1  MB <- empty
2  repeat                                              # grow
3      X* <- argmax over X not in MB of assoc(T, X | MB)
4      if ci(T, X*, MB) shows dependence:  MB <- MB + {X*}
5  until no variable is added
6  for each X in MB:                                   # shrink
7      if ci(T, X, MB - {X}) shows independence:  MB <- MB - {X}
8  return MB
```

## Properties

- Sound in the large sample limit under faithfulness.
- Variants (for example Inter-IAMB) interleave the grow and the shrink phases. [[FBED]] and MMPC use smaller conditioning sets and need fewer samples.

## In ETIA-JAX

**Status:** not in ETIA-JAX and not planned. ETIA does not have this item.

## References

- Tsamardinos, I., Aliferis, C. F. and Statnikov, A. (2003). Algorithms for large scale Markov blanket discovery. In *Proceedings of the 16th International FLAIRS Conference*, 376–381.
- Aliferis, C. F., Statnikov, A., Tsamardinos, I., Mani, S. and Koutsoukos, X. D. (2010). Local causal and Markov blanket induction for causal discovery and feature selection for classification. Part I: algorithms and empirical evaluation. *Journal of Machine Learning Research* 11: 171–234. [JMLR](https://jmlr.org/papers/v11/aliferis10a.html)

**Not verified.** Tsamardinos et al. (2003) is not in the corpus (no open copy from the publisher). The description follows Aliferis et al. (2010) and the abstract of the 2003 paper.

## See also

[[Markov-Blanket]] · [[FBED]] · [[SES]]

## Review

- [ ] **Reviewed.** After you check this entry against its references, edit this page and change `[ ]` to `[x]` on this line. To cancel the review, change `[x]` back to `[ ]`.
