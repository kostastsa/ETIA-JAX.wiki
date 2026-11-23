# Entry template

Copy this text to a new page, or run `python3 _tools/wiki.py new` to make a stub. The [[Wiki-Guide]] gives the values of the status fields. [[PC]] and [[FisherZ]] are examples of full entries.

````markdown
# Full name

| Field | Value |
|---|---|
| Family | [[Family-Name]] |
| Group | Subgroup (optional) |
| Kind | algorithm |
| In ETIA-JAX | done (increment N, `etia_jax.module.function`) |
| Entry | draft |
| Review | unchecked |

## Summary

One or two sentences: what the item does and what it gives.

## Assumptions

- The assumptions on the data and on the causal model (for example causal sufficiency, faithfulness, Gaussian errors).

## Description

The idea and the steps in text. Define each symbol before you use it. Link each concept to its page.

## Pseudo-code

```text
Input:  ...
Output: ...

1  ...
2  ...
```

## Properties

- **Correctness.** What the output is under the assumptions, with a citation.
- **Cost.** The number of tests, the run time, or the memory.
- **Limits.** The known failure cases.

## Variants

- [[Other-Entry]]: the difference in one sentence.

## In ETIA-JAX

- **Call.** The function and its main parameters.
- **Two modes.** The default mode and the compatibility mode, if the item has one.
- **Agreement with ETIA.** The result of the comparison with the reference fixtures.

## References

- Author, A. and Author, B. (year). Title. *Venue* volume(issue): pages. [doi:...](https://doi.org/...)

**Not verified.** The details that you could not check.

## See also

[[Entry-1]] · [[Entry-2]] · [[Family-Name]]
````
