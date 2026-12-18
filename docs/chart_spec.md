# Chart spec

Three charts. Each is a written spec plus the table of values it plots (no images).

## Chart 1: Top ten districts by base score

- Type: horizontal bar chart, rank 1 at the top.
- x axis: base score (weighted z-score sum). y axis: district.
- Colour: dark for stable districts, light for the others. Label each bar with its score.
- Title: Top ten Tier-2 districts, base weights. Footnote: income is not part of the score.

| rank | district_id | district | state | score | stable |
|---|---|---|---|---|---|
| 1 | 1225 | Jainagar | West Bengal | 1.9207 | yes |
| 2 | 1130 | Jaigarh | Tamil Nadu | 1.5845 | yes |
| 3 | 1150 | Surnagar | Kerala | 1.5521 | yes |
| 4 | 1146 | Shivgarh | Kerala | 1.3984 | yes |
| 5 | 1123 | Devora | Tamil Nadu | 1.2279 | yes |
| 6 | 1148 | Devganj | Kerala | 1.1946 | yes |
| 7 | 1210 | Bhaur | Odisha | 1.0724 | no |
| 8 | 1125 | Lakpally | Tamil Nadu | 1.0523 | no |
| 9 | 1142 | Laknagar | Kerala | 0.9229 | no |
| 10 | 1167 | Ramwada | Punjab | 0.8868 | no |

## Chart 2: Shortlist stability under alternative weights

- Type: vertical bar chart, one bar per alternative weight set.
- y axis: districts shared with the base top ten (0 to 10). Label each bar with the count.
- Title: How many of the base top ten survive each reweighting.

| weight set | growth | literacy | internet | overlap with base top ten |
|---|---|---|---|---|
| growth-heavy | 0.60 | 0.20 | 0.20 | 9 |
| literacy-heavy | 0.20 | 0.50 | 0.30 | 9 |
| digital-heavy | 0.25 | 0.25 | 0.50 | 7 |

## Chart 3: State view of the Tier-2 pool

- Type: horizontal bar chart of mean growth percent by state, sorted descending.
- x axis: mean growth percent. y axis: state. Label each bar with the district count.
- Title: Mean Tier-2 population growth by state.

| state | districts | mean_growth_pct | mean_literacy_pct | mean_internet_pct |
|---|---|---|---|---|
| Tamil Nadu | 9 | 15.7766 | 81.8444 | 33.1392 |
| Odisha | 9 | 13.3074 | 76.6111 | 21.3281 |
| West Bengal | 9 | 12.2599 | 76.3333 | 29.6111 |
| Madhya Pradesh | 8 | 11.7846 | 73.1000 | 20.8625 |
| Rajasthan | 9 | 11.0295 | 70.6889 | 18.9556 |
| Kerala | 9 | 10.8830 | 81.6444 | 46.9667 |
| Punjab | 9 | 10.7597 | 73.3111 | 32.7562 |
| Gujarat | 9 | 10.4663 | 73.8333 | 30.2111 |
| Uttar Pradesh | 9 | 9.9677 | 76.0778 | 23.3111 |
| Karnataka | 9 | 9.9246 | 74.8778 | 26.2778 |
| Maharashtra | 9 | 9.7517 | 73.5667 | 29.1066 |
| Bihar | 9 | 9.7468 | 74.1667 | 15.4889 |
