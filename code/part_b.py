"""Part B: state-level view and correlation check on the Tier-2 pool.

Run from the repository root after code/part_a.py.
"""
import sys

sys.path.insert(0, ".")

import os

import numpy as np
import pandas as pd

from helpers import fmt

DATA, OUT, DOCS = "data", "outputs", "docs"
COLS = ["growth_pct", "literacy_pct", "internet_users_pct", "per_capita_income_inr"]




def main():
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(DOCS, exist_ok=True)
    df = pd.read_csv(f"{DATA}/tier2_clean.csv")

    st = (df.groupby("state")
            .agg(districts=("district_id", "count"),
                 mean_growth_pct=("growth_pct", "mean"),
                 mean_literacy_pct=("literacy_pct", "mean"),
                 mean_internet_pct=("internet_users_pct", "mean"))
            .reset_index()
            .sort_values(["mean_growth_pct", "state"], ascending=[False, True])
            .reset_index(drop=True))
    st.to_csv(f"{OUT}/part_b_state_table.csv", index=False, float_format="%.4f")

    corr = df[COLS].corr()
    out = corr.copy()
    out.insert(0, "indicator", COLS)
    out.to_csv(f"{OUT}/part_b_correlation.csv", index=False, float_format="%.4f")

    R = {}
    R["state_count_tier2"] = len(st)
    for key, col in (("growth", "mean_growth_pct"), ("literacy", "mean_literacy_pct"),
                     ("internet", "mean_internet_pct")):
        i = st[col].idxmax()
        R[f"top_state_by_{key}"] = st.loc[i, "state"]
        R[f"top_state_{key}_pct"] = st.loc[i, col]
    R["corr_growth_literacy"] = corr.loc["growth_pct", "literacy_pct"]
    R["corr_growth_internet"] = corr.loc["growth_pct", "internet_users_pct"]
    R["corr_literacy_internet"] = corr.loc["literacy_pct", "internet_users_pct"]
    R["corr_internet_income"] = corr.loc["internet_users_pct", "per_capita_income_inr"]
    R["corr_literacy_income"] = corr.loc["literacy_pct", "per_capita_income_inr"]
    pairs = [f"{a} & {b}" for i, a in enumerate(COLS) for b in COLS[i + 1:]
             if abs(corr.loc[a, b]) > 0.70]
    R["pairs_above_0_70"] = "; ".join(pairs) if pairs else "none"
    R["pairs_above_0_70_count"] = len(pairs)

    with open(f"{OUT}/part_b_results.txt", "w") as f:
        for k, v in R.items():
            f.write(f"{k} = {fmt(v)}\n")

    # findings draft: every number below is read from the outputs above
    lines = ["# Part B findings", "",
             f"The Tier-2 pool covers {fmt(R['state_count_tier2'])} states and {len(df)} districts.", "",
             "## State view", "",
             f"- Highest mean growth: {R['top_state_by_growth']} at {fmt(R['top_state_growth_pct'])} percent.",
             f"- Highest mean literacy: {R['top_state_by_literacy']} at {fmt(R['top_state_literacy_pct'])} percent.",
             f"- Highest mean internet use: {R['top_state_by_internet']} at {fmt(R['top_state_internet_pct'])} percent.",
             "", "## Correlation check (Pearson, Tier-2 districts)", "",
             f"- growth and literacy: {fmt(R['corr_growth_literacy'])}",
             f"- growth and internet: {fmt(R['corr_growth_internet'])}",
             f"- literacy and internet: {fmt(R['corr_literacy_internet'])}",
             f"- internet and income: {fmt(R['corr_internet_income'])}",
             f"- literacy and income: {fmt(R['corr_literacy_income'])}", ""]
    if pairs:
        lines.append(f"Pairs with absolute correlation above 0.70 ({len(pairs)}): {R['pairs_above_0_70']}. "
                     "These indicators overlap, so weighting both would count the same signal twice. "
                     "Income is never weighted, so a flagged pair that includes income does not double count "
                     "in the score; one weighted indicator carries that signal.")
    else:
        lines.append("No pair of indicators has an absolute correlation above 0.70 "
                     "(pairs_above_0_70_count = 0), so the three criteria are not double counting one signal.")
    lines.append("")
    lines.append("Income is shown for context and is not weighted in the score.")
    with open(f"{DOCS}/part_b_findings.md", "w") as f:
        f.write("\n".join(lines) + "\n")
    print("part_b done")


if __name__ == "__main__":
    main()
