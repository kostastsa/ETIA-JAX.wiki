# Map

This page shows the families of the wiki and the main relations between them. An arrow A → B means "B uses A" or "B extends A".

```mermaid
flowchart LR
  F[Foundations<br/>DAGs, d-separation,<br/>CPDAG, MAG, PAG]
  CI[CI tests]
  SC[Scores]
  CB[Constraint-based<br/>PC, CPC, FCI family]
  SB[Score-based<br/>FGES]
  HY[Hybrid<br/>GFCI]
  TS[Time series<br/>SVAR-FCI, PCMCI family]
  CO[Continuous optimization<br/>NOTEARS, SAM]
  FM[Functional models<br/>LiNGAM, ANM]
  FS[Feature selection<br/>FBED, SES]
  TV[Tuning and validation<br/>OCT]
  INF[Causal inference<br/>adjustment, queries]

  F --> CB
  F --> SB
  F --> INF
  CI --> CB
  CI --> FS
  SC --> SB
  CB --> HY
  SB --> HY
  CB --> TS
  SB --> TS
  CI --> TS
  CB --> TV
  SB --> TV
  HY --> TV
  CO --> TV
  FS --> TV
  TV --> INF
```

## How to read the map

- **Inputs of a search.** The [[CI tests|Family-CI-Tests]] and the scores give the access to the data. Constraint-based searches use CI tests. Score-based searches use scores. Hybrid searches use both.
- **Outputs of a search.** Each search gives a graph of the [[Foundations|Family-Foundations]]: a [[CPDAG]], a [[PAG]] or a weighted DAG.
- **The ETIA pipeline.** ETIA selects the predictors with [[Feature selection|Family-Feature-Selection]]. Then it runs the searches with many configurations and selects one with [[OCT]]. At the end, [[Causal inference|Family-Causal-Inference]] answers questions on the selected graph.
- **Not in ETIA.** The [[Functional causal models|Family-Functional-Models]] use the form of the equations. They can orient edges that the other families leave unoriented.

## Output of each family

| Family | Data | Latent variables | Output |
|---|---|---|---|
| [[Family-Constraint-Based]] | any (with a suitable CI test) | PC, CPC: no. FCI family: yes | CPDAG or PAG |
| [[Family-Score-Based]] | any (with a suitable score) | no | CPDAG |
| [[Family-Hybrid]] | any | yes | PAG |
| [[Family-Time-Series]] | time series | SVAR-FCI, SVAR-GFCI, LPCMCI: yes | lagged PAG or graph |
| [[Family-Continuous-Optimization]] | continuous (SAM: also mixed) | no | weighted DAG |
| [[Family-Functional-Models]] | continuous | no (basic forms) | DAG |
