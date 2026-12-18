# Tier-2 district launch shortlist: Decision Pack

Shortlists ten Tier-2 districts for a consumer-brand launch using synthetic district data. Criteria and weights: population growth, literacy and internet use (base 0.40, 0.30, 0.30). Income is shown but not weighted.

## Run order (from the repository root, Python 3.9+)

```
pip install -r requirements.txt
python generate_data.py
python code/part_a.py
python code/part_b.py
python code/part_c.py
```

`data/` is generated and is not committed.

## Fingerprint

```
demographics_raw.csv rows = 248
digital_economy_raw.csv rows = 246
sum of population_2011 = 375457282
sum of per_capita_income_inr = 20888529
```

`outputs/fingerprint.txt` is written by `code/part_a.py` from the generated files and must match the lines above.

## Layout

- `code/` part_a.py (clean and join), part_b.py (state view, correlation), part_c.py (scoring, stability, shortlist)
- `outputs/` fingerprint, three results files, part_b_state_table.csv, part_b_correlation.csv, part_c_top10.csv
- `docs/` kpi_tree, data_dictionary, part_b_findings, part_c_findings, chart_spec, executive_memo
- `agent/` agent_spec, grounding_pack, baseline_run, run_1, verification_log

## Conventions followed

Pinned cleaning order, z-scores with pandas mean() and std() over the Tier-2 pool, ranking by score descending, rounding to 4 decimals only when printing.

## Our own choices where the brief is silent

- Ties in score are broken by district_id ascending.
- Borderline rule: in the top ten of at least one weight set but not all four.
- pairs_above_0_70 lists indicator pairs (growth_pct, literacy_pct, internet_users_pct, per_capita_income_inr) joined by "; ".
- State names: lower-case, strip, synonyms, near-identical spellings merged, then title-case.

## AI assistance disclosure

Claude (an AI assistant) helped with these parts: `code/part_a.py` (cleaning and join), `code/part_b.py` (state view and correlation), `code/part_c.py` (z-scores, weight stability, shortlist, and the generated findings, memo, chart spec and grounding pack), the README, and the first drafts of `docs/kpi_tree.md`, `docs/data_dictionary.md` and `agent/agent_spec.md`. `generate_data.py` and `helpers.py` are the files supplied with the brief, unchanged. Every number comes from running the code. For Part D, the baseline run and run 1 were done with fresh Claude instances (no files, tools or web access), and run 1's five questions were sent in one message instead of five. The replies are pasted verbatim, and every claim was checked against the committed outputs in `agent/verification_log.md`. No personal information was used; the data is synthetic.
