# Grounding pack

Synthetic data only. No personal information. The assistant may use only the facts below.

## Part A results

raw_demographic_rows = 248
duplicate_rows = 12
demographic_rows_after_dedupe = 236
distinct_state_spellings_before = 19
distinct_state_after = 12
impossible_literacy = 3
zero_population_2021 = 2
median_valid_literacy = 75.4000
blank_internet = 14
blank_smartphone = 11
mean_internet_observed = 27.9530
mean_smartphone_observed = 25.1102
economy_rows = 246
economy_only_rows = 10
inner_merge_rows = 236
rows_after_dropping_zero_population = 234
districts_Tier_1 = 12
districts_Tier_2 = 107
districts_Tier_3 = 115
tier2_mean_growth_pct = 11.3003
tier2_mean_literacy_pct = 75.5271
tier2_mean_internet_pct = 27.3951
tier2_mean_income_inr = 85338.1682

## Part B results

state_count_tier2 = 12
top_state_by_growth = Tamil Nadu
top_state_growth_pct = 15.7766
top_state_by_literacy = Tamil Nadu
top_state_literacy_pct = 81.8444
top_state_by_internet = Kerala
top_state_internet_pct = 46.9667
corr_growth_literacy = 0.1664
corr_growth_internet = -0.0237
corr_literacy_internet = 0.4018
corr_internet_income = 0.8077
corr_literacy_income = 0.3111
pairs_above_0_70 = internet_users_pct & per_capita_income_inr
pairs_above_0_70_count = 1

## Part C results

rank_1_district_id = 1225
rank_1_score = 1.9207
rank_2_district_id = 1130
rank_2_score = 1.5845
rank_3_district_id = 1150
rank_3_score = 1.5521
rank_10_district_id = 1167
rank_10_score = 0.8868
rank_11_score = 0.7915
overlap_with_base_growth = 9
overlap_with_base_literacy = 9
overlap_with_base_digital = 7
stable_in_all_four_count = 6
stable_in_all_four_ids = 1225; 1130; 1150; 1146; 1123; 1148
top10_states_distinct = 5

## Shortlist (district_id, state, district, score)

1225, West Bengal, Jainagar, 1.9207
1130, Tamil Nadu, Jaigarh, 1.5845
1150, Kerala, Surnagar, 1.5521
1146, Kerala, Shivgarh, 1.3984
1123, Tamil Nadu, Devora, 1.2279
1148, Kerala, Devganj, 1.1946
1210, Odisha, Bhaur, 1.0724
1125, Tamil Nadu, Lakpally, 1.0523
1142, Kerala, Laknagar, 0.9229
1167, Punjab, Ramwada, 0.8868

## Rules

- Score = weighted sum of z-scores for growth, literacy, internet. Income is not weighted.
- Base weights 0.40, 0.30, 0.30. Alternatives: growth-heavy 0.60/0.20/0.20, literacy-heavy 0.20/0.50/0.30, digital-heavy 0.25/0.25/0.50.
- Borderline = in some top ten but not all four.
- If a number is not in this pack, say it is not available.
