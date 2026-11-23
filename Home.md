# ETIA-JAX wiki

This wiki is an inventory of the algorithms and concepts of causal discovery and causal inference. It has four uses:

1. **Reference.** Each entry gives a description, pseudo-code, the properties and the references (papers and books).
2. **Inventory of ETIA-JAX.** Each algorithm, CI test, score and procedure tells if [ETIA-JAX](https://github.com/kostastsa/ETIA-JAX) implements it, and in which increment. Concepts (theory) have no status.

A red ❌ under the title of an entry shows that nobody reviewed the entry yet.
3. **Future work.** Entries with "In ETIA-JAX: no" are candidates for later increments.
4. **Map of the field.** The [[Map]] shows the families and their relations.

ETIA-JAX is a port of ETIA to Python and JAX. Thus each algorithm of ETIA is "done" or "planned" in ETIA-JAX.

## Families

| Family | Contents |
|---|---|
| [Foundations](Foundations) | Causal graphs, separation, equivalence classes, orientation rules |
| [Conditional independence tests](Family-CI-Tests) | The 14 CI tests of ETIA and others |
| [Constraint-based search](Family-Constraint-Based) | PC, CPC, the FCI family |
| [Scores and score-based search](Family-Score-Based) | BIC and BDeu scores, FGES |
| [Hybrid search](Family-Hybrid) | GFCI |
| [Time series](Family-Time-Series) | SVAR-FCI, SVAR-GFCI, the PCMCI family |
| [Continuous optimization](Family-Continuous-Optimization) | NOTEARS, SAM |
| [Functional causal models](Family-Functional-Models) | LiNGAM, additive noise models |
| [Feature selection](Family-Feature-Selection) | Markov blankets, FBED, SES |
| [Tuning and validation](Family-Tuning-Validation) | OCT, the CausalLearner |
| [Causal inference](Family-Causal-Inference) | Adjustment sets, path queries, edge confidence |

## Pages for all entries

- [[Status]]: all entries with their status in ETIA-JAX, the state of the text, and the review.
- [[Bibliography]]: all references, with the pages that cite them.
- [[Wiki-Guide]]: how to write an entry, the status values, and how to mark a review.
- [[Entry-Template]]: the template of an entry.
