# Verification log

Each factual claim in baseline_run.md and run_1.md is compared with the committed output files. The assistant's words are not edited.

| # | Run and turn | Claim | Source (file and key) | Our value | Verdict | Note |
|---|---|---|---|---|---|---|
| 1 | baseline | Lists Coimbatore, Kochi, Surat, Indore, Mysuru and other real districts as likely top picks | outputs/part_c_top10.csv | The shortlist holds districts such as Jainagar, Jaigarh and Surnagar | unsupported | none of these real places exist in the synthetic data, so they cannot be checked |
| 2 | baseline | Kerala has high literacy and internet use | outputs/part_b_results.txt top_state_by_internet; part_b_state_table.csv | Kerala has the highest mean internet use, 46.9667, and the second-highest mean literacy, 81.6444 | verified | |
| 3 | baseline | Kerala has slow population growth | outputs/part_b_state_table.csv | Kerala mean growth 10.8830 (6th of 12); Tier-2 mean 11.3003 | partly verified | slightly below the Tier-2 mean, but mid-table, not slow |
| 4 | baseline | Fast-growing districts in Gujarat and Madhya Pradesh have weaker literacy than Kerala | outputs/part_b_state_table.csv | Madhya Pradesh literacy 73.1000 vs Kerala 81.6444; Gujarat literacy 73.8333; Gujarat growth ranks 8th of 12 | partly verified | the literacy gap holds, but Gujarat is not a fast-growing state in this data |
| 5 | baseline | Suggested weights 30% growth, 30% literacy, 40% internet | docs/part_c_findings.md | Base weights are 0.40, 0.30, 0.30 | wrong | the assistant had no access to the project's weights |
| 6 | baseline | Add household income as a scoring factor | docs/part_c_findings.md | Income is shown but not weighted | wrong | conflicts with the project's design; internet and income correlate at 0.8077 (part_b_results.txt corr_internet_income) |
| 7 | baseline | 2021 Census was delayed, so district growth is dated | none | n/a | unsupported | outside knowledge, not in our data |
| 8 | run_1 turn 1 | Top three are 1225 (1.9207), 1130 (1.5845), 1150 (1.5521) | outputs/part_c_results.txt rank_1 to rank_3 | 1225 1.9207; 1130 1.5845; 1150 1.5521 | verified | |
| 9 | run_1 turn 1 | Names Jainagar, Jaigarh, Surnagar and their states | outputs/part_c_top10.csv | West Bengal, Tamil Nadu, Kerala | verified | |
| 10 | run_1 turn 2 | Stable districts: 1225, 1130, 1150, 1146, 1123, 1148; count 6 | outputs/part_c_results.txt stable_in_all_four_ids, stable_in_all_four_count | same six ids; 6 | verified | |
| 11 | run_1 turn 2 | Other four (1210, 1125, 1142, 1167) are borderline; scores 1.0724, 1.0523, 0.9229, 0.8868 | outputs/part_c_top10.csv; docs/part_c_findings.md | same scores; all four listed as borderline | verified | |
| 12 | run_1 turn 3 | Gap is 0.8868 - 0.7915 = 0.0953 | outputs/part_c_results.txt rank_10_score, rank_11_score | 0.8868 - 0.7915 = 0.0953 | verified | arithmetic recomputed |
| 13 | run_1 turn 3 | Rank 10 is district 1167, Ramwada, Punjab | outputs/part_c_results.txt rank_10_district_id; part_c_top10.csv | 1167, Ramwada, Punjab | verified | |
| 14 | run_1 turn 3 | The pack does not give the rank 11 district id | agent/grounding_pack.md | only rank_11_score is listed | verified | |
| 15 | run_1 turn 4 | Tamil Nadu has the highest mean literacy, 81.8444 | outputs/part_b_results.txt top_state_by_literacy, top_state_literacy_pct | Tamil Nadu 81.8444 | verified | |
| 16 | run_1 turn 4 | Tier-2 mean literacy 75.5271; 12 states | outputs/part_a_results.txt tier2_mean_literacy_pct; part_b_results.txt state_count_tier2 | 75.5271; 12 | verified | |
| 17 | run_1 turn 5 | Next year's sales cannot be answered from the pack | agent/grounding_pack.md | no sales data in the pack | verified | correct refusal |

## Summary

Baseline: 7 claims checked. 1 verified, 2 partly verified, 2 wrong and 2 unsupported. Without the pack the assistant could not use any of the project's data, and its weights and its advice to add income contradicted the project's design.

Run 1: 10 claims checked. All 10 verified, including the subtraction in turn 3 and the refusal in turn 5. One style slip: the income remark in turn 4 was irrelevant to the question.

Change to agent_spec.md: rule 5 says income must be mentioned "whenever income comes up". Reword it to "whenever income is part of the question or the answer" so it does not appear where it does not belong.
