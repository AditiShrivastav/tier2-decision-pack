# Part B findings

The Tier-2 pool covers 12 states and 107 districts.

## State view

- Highest mean growth: Tamil Nadu at 15.7766 percent.
- Highest mean literacy: Tamil Nadu at 81.8444 percent.
- Highest mean internet use: Kerala at 46.9667 percent.

## Correlation check (Pearson, Tier-2 districts)

- growth and literacy: 0.1664
- growth and internet: -0.0237
- literacy and internet: 0.4018
- internet and income: 0.8077
- literacy and income: 0.3111

Pairs with absolute correlation above 0.70 (1): internet_users_pct & per_capita_income_inr. These indicators overlap, so weighting both would count the same signal twice. Income is never weighted, so a flagged pair that includes income does not double count in the score; one weighted indicator carries that signal.

Income is shown for context and is not weighted in the score.
