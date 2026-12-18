"""Part A: clean and join the two raw tables in the pinned order.

Run from the repository root after `python generate_data.py`.
Writes outputs/fingerprint.txt, outputs/part_a_results.txt and data/tier2_clean.csv.
"""
import sys

sys.path.insert(0, ".")

import difflib
import os
import re

import numpy as np
import pandas as pd

from helpers import fmt

DATA, OUT = "data", "outputs"
# abbreviations are listed after punctuation is removed ("M.P." -> "mp")
SYNONYMS = {"mp": "madhya pradesh", "up": "uttar pradesh", "tn": "tamil nadu", "wb": "west bengal",
            "hp": "himachal pradesh", "w bengal": "west bengal", "orissa": "odisha", "uttaranchal": "uttarakhand",
            "pondicherry": "puducherry"}




def norm_state(s):
    s = re.sub(r"\s+", " ", str(s).strip().lower()).replace("&", "and").replace(".", "")
    return SYNONYMS.get(s, s)


def standardise_states(series):
    """strip, lower-case, apply synonyms, merge near-identical spellings, title-case."""
    keys = series.map(norm_state)
    canon, mapping = [], {}
    for k in keys.value_counts().index.tolist():
        m = difflib.get_close_matches(k, canon, n=1, cutoff=0.85)
        if m:
            mapping[k] = m[0]
        else:
            canon.append(k)
            mapping[k] = k
    return keys.map(mapping).str.title()


def norm_tier(s):
    m = re.search(r"(\d)", str(s))
    return f"Tier-{m.group(1)}" if m else str(s).strip()


def main():
    os.makedirs(OUT, exist_ok=True)
    dem_raw = pd.read_csv(f"{DATA}/demographics_raw.csv")
    eco = pd.read_csv(f"{DATA}/digital_economy_raw.csv")

    with open(f"{OUT}/fingerprint.txt", "w") as f:
        f.write(f"demographics_raw.csv rows = {len(dem_raw)}\n")
        f.write(f"digital_economy_raw.csv rows = {len(eco)}\n")
        f.write(f"sum of population_2011 = {int(dem_raw['population_2011'].sum())}\n")
        f.write(f"sum of per_capita_income_inr = {int(eco['per_capita_income_inr'].sum())}\n")

    R = {}
    R["raw_demographic_rows"] = len(dem_raw)

    # (1) drop exact duplicates, keep first
    dem = dem_raw.drop_duplicates(keep="first").reset_index(drop=True)
    R["duplicate_rows"] = len(dem_raw) - len(dem)
    R["demographic_rows_after_dedupe"] = len(dem)

    # (2) count defects (before any replacement)
    R["distinct_state_spellings_before"] = dem["state"].nunique()

    # (3) standardise state names
    dem["state"] = standardise_states(dem["state"])
    R["distinct_state_after"] = dem["state"].nunique()
    if R["distinct_state_after"] != 12:
        print("WARNING: expected 12 states, got", R["distinct_state_after"],
              "- extend SYNONYMS in part_a.py")

    # (4) literacy above 100 -> median of valid values, computed before replacement
    bad_lit = dem["literacy_pct"] > 100
    median_valid = dem.loc[~bad_lit, "literacy_pct"].median()
    R["impossible_literacy"] = int(bad_lit.sum())
    R["zero_population_2021"] = int((dem["population_2021"] == 0).sum())
    R["median_valid_literacy"] = median_valid
    dem.loc[bad_lit, "literacy_pct"] = median_valid

    # (5) fill blank internet and smartphone with observed means (whole digital table as read)
    R["blank_internet"] = int(eco["internet_users_pct"].isna().sum())
    R["blank_smartphone"] = int(eco["smartphone_users_pct"].isna().sum())
    mean_int = eco["internet_users_pct"].mean()
    mean_sm = eco["smartphone_users_pct"].mean()
    R["mean_internet_observed"] = mean_int
    R["mean_smartphone_observed"] = mean_sm
    eco = eco.copy()
    eco["internet_users_pct"] = eco["internet_users_pct"].fillna(mean_int)
    eco["smartphone_users_pct"] = eco["smartphone_users_pct"].fillna(mean_sm)
    if eco["district_id"].duplicated().any():
        print("NOTE: duplicate district_id in digital table; join keeps them as read.")

    R["economy_rows"] = len(eco)
    economy_only = int((~eco["district_id"].isin(dem["district_id"])).sum())

    # (6) inner join on district_id
    m = dem.merge(eco, on="district_id", how="inner")
    R["inner_merge_rows"] = len(m)
    R["economy_only_rows"] = economy_only

    # (7) drop zero 2021 population
    m = m[m["population_2021"] != 0].copy()
    R["rows_after_dropping_zero_population"] = len(m)

    # (8) growth
    m["growth_pct"] = (m["population_2021"] - m["population_2011"]) / m["population_2011"] * 100
    m["city_tier"] = m["city_tier"].map(norm_tier)
    for t in (1, 2, 3):
        R[f"districts_Tier_{t}"] = int((m["city_tier"] == f"Tier-{t}").sum())

    # (9) keep Tier-2
    t2 = m[m["city_tier"] == "Tier-2"].reset_index(drop=True)
    R["tier2_mean_growth_pct"] = t2["growth_pct"].mean()
    R["tier2_mean_literacy_pct"] = t2["literacy_pct"].mean()
    R["tier2_mean_internet_pct"] = t2["internet_users_pct"].mean()
    R["tier2_mean_income_inr"] = t2["per_capita_income_inr"].mean()

    t2.to_csv(f"{DATA}/tier2_clean.csv", index=False)
    with open(f"{OUT}/part_a_results.txt", "w") as f:
        for k, v in R.items():
            f.write(f"{k} = {fmt(v)}\n")
    print("part_a done")


if __name__ == "__main__":
    main()
