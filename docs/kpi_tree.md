# KPI tree

Decision: which ten Tier-2 districts should a consumer brand launch in first?

```
Launch shortlist quality
|-- Market momentum
|   `-- growth_pct = (population_2021 - population_2011) / population_2011 x 100   [weighted]
|-- Consumer readiness
|   |-- literacy_pct                                                                [weighted]
|   `-- internet_users_pct                                                          [weighted]
|-- Context shown but not weighted
|   |-- per_capita_income_inr
|   |-- smartphone_users_pct
|   `-- urban_pct
`-- Robustness
    |-- overlap of top ten under three alternative weight sets
    `-- stable districts (in the top ten under all four weight sets)
```

Scope: districts with city_tier = Tier-2 after cleaning and joining.
