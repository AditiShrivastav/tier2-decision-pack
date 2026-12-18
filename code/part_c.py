"""Part C: z-score the Tier-2 pool, test weight stability, write the shortlist.

Run from the repository root after code/part_b.py.
"""
import sys

sys.path.insert(0, ".")

import os

import numpy as np
import pandas as pd

from helpers import fmt

DATA, OUT, DOCS, AGENT = "data", "outputs", "docs", "agent"
WEIGHTS = {"base": (0.40, 0.30, 0.30), "growth": (0.60, 0.20, 0.20),
           "literacy": (0.20, 0.50, 0.30), "digital": (0.25, 0.25, 0.50)}




def main():
    for d in (OUT, DOCS, AGENT):
        os.makedirs(d, exist_ok=True)
    df = pd.read_csv(f"{DATA}/tier2_clean.csv")
    df["z_growth"] = (df["growth_pct"] - df["growth_pct"].mean()) / df["growth_pct"].std()
    df["z_literacy"] = (df["literacy_pct"] - df["literacy_pct"].mean()) / df["literacy_pct"].std()
    df["z_internet"] = (df["internet_users_pct"] - df["internet_users_pct"].mean()) / df["internet_users_pct"].std()

    def ranked(w):
        d = df.copy()
        d["score"] = w[0] * d["z_growth"] + w[1] * d["z_literacy"] + w[2] * d["z_internet"]
        return d.sort_values(["score", "district_id"], ascending=[False, True]).reset_index(drop=True)

    runs = {k: ranked(w) for k, w in WEIGHTS.items()}
    base = runs["base"]
    top = {k: set(r["district_id"].head(10)) for k, r in runs.items()}
    base_top = list(base["district_id"].head(10))

    R = {}
    for i in (1, 2, 3, 10):
        R[f"rank_{i}_district_id"] = base.loc[i - 1, "district_id"]
        R[f"rank_{i}_score"] = base.loc[i - 1, "score"]
    R["rank_11_score"] = base.loc[10, "score"]
    for k in ("growth", "literacy", "digital"):
        R[f"overlap_with_base_{k}"] = len(top["base"] & top[k])
    stable = [d for d in base_top if all(d in top[k] for k in ("growth", "literacy", "digital"))]
    R["stable_in_all_four_count"] = len(stable)
    R["stable_in_all_four_ids"] = "; ".join(str(s) for s in stable) if stable else "none"
    top10 = base.head(10)
    R["top10_states_distinct"] = top10["state"].nunique()

    top10[["district_id", "state", "district", "z_growth", "z_literacy", "z_internet", "score"]] \
        .to_csv(f"{OUT}/part_c_top10.csv", index=False, float_format="%.4f")
    with open(f"{OUT}/part_c_results.txt", "w") as f:
        for k, v in R.items():
            f.write(f"{k} = {fmt(v)}\n")

    # borderline rule (stated in findings): in any top ten but not in all four
    union = set().union(*top.values())
    borderline = [d for d in base["district_id"] if d in union and d not in stable]
    name = base.set_index("district_id")["district"].to_dict()
    gap = R["rank_10_score"] - R["rank_11_score"]
    inc = df["per_capita_income_inr"].mean()

    L = ["# Part C findings", "",
         "## Method", "",
         f"Each of {len(df)} Tier-2 districts gets z-scores for growth, literacy and internet use "
         "(value minus column mean, divided by column standard deviation, over the Tier-2 pool). "
         "Income is excluded. Score = w_growth x z_growth + w_literacy x z_literacy + w_internet x z_internet.", "",
         "Weight sets (growth, literacy, internet): "
         + "; ".join(f"{k} {w[0]:.2f}/{w[1]:.2f}/{w[2]:.2f}" for k, w in WEIGHTS.items()) + ".", "",
         "## Shortlist (base weights)", ""]
    for i, r in top10.iterrows():
        L.append(f"{i + 1}. {r['district_id']} {r['district']} ({r['state']}), score {fmt(r['score'])}")
    L += ["", "## Stability", "",
          f"Overlap with the base top ten: growth-heavy {R['overlap_with_base_growth']} of 10, "
          f"literacy-heavy {R['overlap_with_base_literacy']} of 10, digital-heavy {R['overlap_with_base_digital']} of 10.",
          f"{R['stable_in_all_four_count']} districts are in the top ten under all four weight sets: {R['stable_in_all_four_ids']}.", "",
          "## Borderline districts", "",
          "Rule used (ours, since the brief sets none): a district is borderline if it is in the top ten of at least one "
          "weight set but not in all four.", ""]
    L += ([f"- {d} {name[d]}" for d in borderline] or ["- none"])
    L += ["", f"Score gap between rank 10 and rank 11 under base weights: {fmt(R['rank_10_score'])} - "
          f"{fmt(R['rank_11_score'])} = {fmt(gap)}.", "",
          "## Recommendation", "",
          f"Launch first in the {R['stable_in_all_four_count']} stable districts. Treat the borderline districts as a second wave "
          "pending local checks. Income is context only: the Tier-2 mean is "
          f"INR {fmt(inc)} per person, and it did not enter the score."]
    with open(f"{DOCS}/part_c_findings.md", "w") as f:
        f.write("\n".join(L) + "\n")

    memo = ["# Executive memo", "",
            f"**Decision:** shortlist ten Tier-2 districts for the consumer-brand launch, scored on population growth, "
            f"literacy and internet use (weights 0.40, 0.30, 0.30). Income is shown, not weighted.", "",
            f"**Result:** {len(df)} Tier-2 districts were scored. The top ten span {R['top10_states_distinct']} states. "
            f"{R['stable_in_all_four_count']} of the ten stay in the top ten under all three alternative weightings "
            f"({R['stable_in_all_four_ids']}). Overlap with the base list is {R['overlap_with_base_growth']}, "
            f"{R['overlap_with_base_literacy']} and {R['overlap_with_base_digital']} of 10 under growth-heavy, "
            "literacy-heavy and digital-heavy weights.", "",
            f"**Risk:** the margin at the cut-off is thin. Rank 10 scores {fmt(R['rank_10_score'])} and rank 11 scores "
            f"{fmt(R['rank_11_score'])}, a gap of {fmt(gap)}. {len(borderline)} districts are borderline by our rule "
            "(in some top ten, not all).", "",
            "**Next step:** launch in the stable districts first and validate the borderline ones locally before committing "
            "budget."]
    text = "\n".join(memo)
    assert len(text.split()) <= 300, "memo too long"
    with open(f"{DOCS}/executive_memo.md", "w") as f:
        f.write(text + "\n")

    st = pd.read_csv(f"{OUT}/part_b_state_table.csv")
    chart = ["# Chart spec", "",
             "Three charts. Each is a written spec plus the table of values it plots (no images).", "",
             "## Chart 1: Top ten districts by base score", "",
             "- Type: horizontal bar chart, rank 1 at the top.",
             "- x axis: base score (weighted z-score sum). y axis: district.",
             "- Colour: dark for stable districts, light for the others. Label each bar with its score.",
             "- Title: Top ten Tier-2 districts, base weights. Footnote: income is not part of the score.", "",
             "| rank | district_id | district | state | score | stable |", "|---|---|---|---|---|---|"]
    for i, r in top10.iterrows():
        chart.append(f"| {i + 1} | {r['district_id']} | {r['district']} | {r['state']} | {fmt(r['score'])} | "
                     f"{'yes' if r['district_id'] in stable else 'no'} |")
    chart += ["", "## Chart 2: Shortlist stability under alternative weights", "",
              "- Type: vertical bar chart, one bar per alternative weight set.",
              "- y axis: districts shared with the base top ten (0 to 10). Label each bar with the count.",
              "- Title: How many of the base top ten survive each reweighting.", "",
              "| weight set | growth | literacy | internet | overlap with base top ten |", "|---|---|---|---|---|"]
    for k in ("growth", "literacy", "digital"):
        w = WEIGHTS[k]
        chart.append(f"| {k}-heavy | {w[0]:.2f} | {w[1]:.2f} | {w[2]:.2f} | {R['overlap_with_base_' + k]} |")
    chart += ["", "## Chart 3: State view of the Tier-2 pool", "",
              "- Type: horizontal bar chart of mean growth percent by state, sorted descending.",
              "- x axis: mean growth percent. y axis: state. Label each bar with the district count.",
              "- Title: Mean Tier-2 population growth by state.", "",
              "| state | districts | mean_growth_pct | mean_literacy_pct | mean_internet_pct |", "|---|---|---|---|---|"]
    for _, r in st.iterrows():
        chart.append(f"| {r['state']} | {int(r['districts'])} | {fmt(r['mean_growth_pct'])} | "
                     f"{fmt(r['mean_literacy_pct'])} | {fmt(r['mean_internet_pct'])} |")
    with open(f"{DOCS}/chart_spec.md", "w") as f:
        f.write("\n".join(chart) + "\n")

    gp = ["# Grounding pack", "",
          "Synthetic data only. No personal information. The assistant may use only the facts below.", "",
          "## Part A results", ""] + open(f"{OUT}/part_a_results.txt").read().splitlines() \
         + ["", "## Part B results", ""] + open(f"{OUT}/part_b_results.txt").read().splitlines() \
         + ["", "## Part C results", ""] + open(f"{OUT}/part_c_results.txt").read().splitlines() \
         + ["", "## Shortlist (district_id, state, district, score)", ""] \
         + [f"{r['district_id']}, {r['state']}, {r['district']}, {fmt(r['score'])}" for _, r in top10.iterrows()] \
         + ["", "## Rules", "",
            "- Score = weighted sum of z-scores for growth, literacy, internet. Income is not weighted.",
            "- Base weights 0.40, 0.30, 0.30. Alternatives: growth-heavy 0.60/0.20/0.20, literacy-heavy 0.20/0.50/0.30, "
            "digital-heavy 0.25/0.25/0.50.",
            "- Borderline = in some top ten but not all four.",
            "- If a number is not in this pack, say it is not available."]
    with open(f"{AGENT}/grounding_pack.md", "w") as f:
        f.write("\n".join(gp) + "\n")
    print("part_c done")


if __name__ == "__main__":
    main()
