# Data dictionary

One row per column of the two raw tables (8 + 4 = 12 rows).

| # | Table | Column | Meaning | Known defect |
|---|---|---|---|---|
| 1 | demographics_raw.csv | district_id | District key, join key | duplicate rows; ids missing from the other table |
| 2 | demographics_raw.csv | state | State name | inconsistent spellings and abbreviations |
| 3 | demographics_raw.csv | district | District name | none noted |
| 4 | demographics_raw.csv | city_tier | Tier-1, Tier-2 or Tier-3 | none noted |
| 5 | demographics_raw.csv | population_2011 | Population in 2011 | none noted |
| 6 | demographics_raw.csv | population_2021 | Population in 2021 | zero values |
| 7 | demographics_raw.csv | literacy_pct | Literacy, percent | values above 100 |
| 8 | demographics_raw.csv | urban_pct | Urban share, percent | none noted |
| 9 | digital_economy_raw.csv | district_id | District key, join key | ids missing from the other table |
| 10 | digital_economy_raw.csv | per_capita_income_inr | Income per person, INR | none noted |
| 11 | digital_economy_raw.csv | internet_users_pct | Internet users, percent | blanks |
| 12 | digital_economy_raw.csv | smartphone_users_pct | Smartphone users, percent | blanks |

## Derived fields (not part of the 12 raw columns)

- growth_pct = (population_2021 - population_2011) / population_2011 x 100
- z_growth, z_literacy, z_internet = (value - Tier-2 column mean) / Tier-2 column standard deviation
- score = weighted sum of the three z-scores; income is not included

## Cleaning order

1. Drop exact duplicate demographic rows, keep first.
2. Count defects.
3. Standardise state names to 12 states.
4. Literacy above 100 becomes the median of valid values (computed before replacement).
5. Blank internet and smartphone cells become the observed column means.
6. Inner join on district_id.
7. Drop rows with population_2021 equal to 0.
8. Compute growth_pct.
9. Keep Tier-2.
