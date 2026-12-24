#!/usr/bin/env python3
"""
Turn the Benchmarking-Cultures-25 dataset (Baack, Buschek & Bohacek, FAccT 2026; CC-BY-4.0)
into the coding templates, so RQ1 (benchmarks that have papers), RQ2 and RQ4b can run on
real 2025 data straight away:

    python from_benchmarking_cultures.py --bc25-dir path/to/benchmarking-cultures-25 --out bc25_coded
    python main_analysis.py --data-dir bc25_coded --out bc25_results --rq 1,2 --static-pool

Download the dataset first from Hugging Face (matybohacek/benchmarking-cultures-25), e.g.
    from huggingface_hub import snapshot_download
    snapshot_download("matybohacek/benchmarking-cultures-25", repo_type="dataset", local_dir="bc25")

What it fills, and what it cannot:
  - builders / releases / release_reports: from models.csv + highlights.csv
    (a 'report' here = a benchmark the builder HIGHLIGHTED, not every benchmark it ran)
  - benchmarks / benchmark_authors: from benchmarks.csv + affiliations.csv
    (lead_country = country with most fractional author credit; lead_org = first listed org)
  - no scores, no independent scores, no agentic reporting fields: RQ3, RQ4a, RQ4c and RQ5
    need your own coding on top.
Column names are matched against a few candidates; if a needed column is not found the
script stops and prints the columns it saw, so you can add the right name below.
"""
import argparse
import glob
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))

ISO2_TO_ISO3 = {
    "US": "USA", "CA": "CAN", "MX": "MEX", "BR": "BRA", "AR": "ARG", "CL": "CHL", "CO": "COL", "PE": "PER",
    "GB": "GBR", "UK": "GBR", "IE": "IRL", "SE": "SWE", "NO": "NOR", "DK": "DNK", "FI": "FIN", "EE": "EST",
    "DE": "DEU", "FR": "FRA", "NL": "NLD", "BE": "BEL", "CH": "CHE", "AT": "AUT", "LU": "LUX", "IT": "ITA",
    "ES": "ESP", "PT": "PRT", "GR": "GRC", "SI": "SVN", "HR": "HRV", "RS": "SRB", "PL": "POL", "CZ": "CZE",
    "HU": "HUN", "RO": "ROU", "BG": "BGR", "UA": "UKR", "RU": "RUS", "CN": "CHN", "HK": "HKG", "TW": "TWN",
    "JP": "JPN", "KR": "KOR", "SG": "SGP", "VN": "VNM", "ID": "IDN", "MY": "MYS", "TH": "THA", "PH": "PHL",
    "IN": "IND", "PK": "PAK", "BD": "BGD", "LK": "LKA", "NP": "NPL", "IR": "IRN", "KZ": "KAZ", "UZ": "UZB",
    "IL": "ISR", "TR": "TUR", "SA": "SAU", "AE": "ARE", "QA": "QAT", "JO": "JOR", "EG": "EGY", "MA": "MAR",
    "TN": "TUN", "DZ": "DZA", "NG": "NGA", "GH": "GHA", "SN": "SEN", "KE": "KEN", "ET": "ETH", "RW": "RWA",
    "UG": "UGA", "TZ": "TZA", "ZA": "ZAF", "CM": "CMR", "AU": "AUS", "NZ": "NZL",
}
NAME_ALIASES = {"united states of america": "USA", "usa": "USA", "us": "USA", "uk": "GBR",
                "south korea": "KOR", "korea": "KOR", "russia": "RUS", "turkey": "TUR", "vietnam": "VNM",
                "uae": "ARE", "taiwan": "TWN", "hong kong": "HKG", "czech republic": "CZE", "iran": "IRN",
                "tanzania": "TZA"}


def pick(df, candidates, what, required=True):
    for c in candidates:
        if c in df.columns:
            return c
    if required:
        sys.exit(f"Could not find a column for {what}. Tried {candidates}. Columns are: {list(df.columns)}")
    return None


def find(bc_dir, name):
    hits = sorted(glob.glob(os.path.join(bc_dir, "**", name), recursive=True))
    core = [h for h in hits if f"{os.sep}core{os.sep}" in h]
    if not (core or hits):
        sys.exit(f"{name} not found under {bc_dir}")
    return pd.read_csv((core or hits)[0])


def to_iso3(values, countries):
    by_name = {n.lower(): i for i, n in zip(countries["iso3"], countries["country"])}
    out = []
    for v in values:
        if pd.isna(v):
            out.append(np.nan)
            continue
        s = str(v).strip()
        if len(s) == 3 and s.upper() in set(countries["iso3"]):
            out.append(s.upper())
        elif len(s) == 2 and s.upper() in ISO2_TO_ISO3:
            out.append(ISO2_TO_ISO3[s.upper()])
        else:
            out.append(by_name.get(s.lower(), NAME_ALIASES.get(s.lower(), np.nan)))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bc25-dir", required=True)
    ap.add_argument("--out", default="bc25_coded")
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)
    countries = pd.read_csv(os.path.join(HERE, "templates", "countries.csv"))
    countries.to_csv(os.path.join(args.out, "countries.csv"), index=False)

    models, bench = find(args.bc25_dir, "models.csv"), find(args.bc25_dir, "benchmarks.csv")
    hl, aff = find(args.bc25_dir, "highlights.csv"), find(args.bc25_dir, "affiliations.csv")

    m_id = pick(models, ["model_id", "id"], "model id")
    m_org = pick(models, ["organization_name", "organization", "builder"], "model builder")
    m_cty = pick(models, ["organization_country", "country"], "builder country")
    m_sec = pick(models, ["organization_sector", "sector"], "builder sector", required=False)
    m_date = pick(models, ["release_date", "released_at", "model_release_date", "date", "published_at"],
                  "model release date", required=False)
    m_name = pick(models, ["model_name", "name", "model"], "model name", required=False)

    b_id = pick(bench, ["benchmark_id", "id"], "benchmark id")
    b_name = pick(bench, ["benchmark_name", "name"], "benchmark name", required=False)
    b_paper = pick(bench, ["paper_id"], "paper id")
    b_date = pick(bench, ["paper_published_at", "published_at", "release_date"], "benchmark date", required=False)
    b_url = pick(bench, ["paper_href", "url"], "paper url", required=False)

    builders = models[[m_org, m_cty] + ([m_sec] if m_sec else [])].drop_duplicates(m_org).copy()
    builders["builder_id"] = builders[m_org]
    builders["name"] = builders[m_org]
    builders["hq_country_iso3"] = to_iso3(builders[m_cty], countries)
    builders["sector"] = builders[m_sec].str.lower() if m_sec else "industry"
    builders["open_weights"] = ""
    builders[["builder_id", "name", "hq_country_iso3", "sector", "open_weights"]].to_csv(
        os.path.join(args.out, "builders.csv"), index=False)

    rel = pd.DataFrame({"release_id": models[m_id], "builder_id": models[m_org],
                        "model_name": models[m_name] if m_name else models[m_id],
                        "release_date": pd.to_datetime(models[m_date], errors="coerce").dt.date if m_date else "2025-12-31",
                        "artifact_type": "release_artifact", "url": ""})
    rel.to_csv(os.path.join(args.out, "releases.csv"), index=False)

    h = hl[[pick(hl, ["model_id"], "highlight model id"), pick(hl, ["benchmark_id"], "highlight benchmark id")]]
    h.columns = ["release_id", "benchmark_id"]
    rr = h.drop_duplicates().assign(self_score="", self_se="", metric="", highlighted=1, scaffold_reported="",
                                    attempts_reported="", cost_reported="", ci_reported="")
    rr.to_csv(os.path.join(args.out, "release_reports.csv"), index=False)

    a = aff.dropna(subset=["paper_id"]).copy()
    a["country_iso3"] = to_iso3(a[pick(a, ["organization_country", "country"], "author country")], countries)
    paper_to_bench = bench[[b_id, b_paper]].dropna().rename(columns={b_id: "benchmark_id", b_paper: "paper_id"})
    a = a.merge(paper_to_bench, on="paper_id")
    a["author_order"] = a.groupby("benchmark_id").cumcount() + 1
    ba = pd.DataFrame({"benchmark_id": a["benchmark_id"], "author_order": a["author_order"],
                       "author_name": a["author_name"], "institution": a["organization_name"], "ror_id": "",
                       "country_iso3": a["country_iso3"],
                       "sector": a.get("organization_sector", pd.Series("", index=a.index)).astype(str).str.lower()})
    ba.to_csv(os.path.join(args.out, "benchmark_authors.csv"), index=False)

    ba["n_auth"] = ba.groupby("benchmark_id")["author_name"].transform("nunique")
    ba["n_aff"] = ba.groupby(["benchmark_id", "author_name"])["author_name"].transform("size")
    ba["w"] = 1 / (ba["n_auth"] * ba["n_aff"])
    lead_cty = ba.groupby(["benchmark_id", "country_iso3"])["w"].sum().reset_index().sort_values(
        "w", ascending=False).drop_duplicates("benchmark_id").set_index("benchmark_id")["country_iso3"]
    lead_org = ba.sort_values("author_order").drop_duplicates("benchmark_id").set_index("benchmark_id")
    sec = ba.groupby(["benchmark_id", "sector"])["w"].sum().reset_index().sort_values(
        "w", ascending=False).drop_duplicates("benchmark_id").set_index("benchmark_id")["sector"]

    out = pd.DataFrame({"benchmark_id": bench[b_id]})
    out["name"] = bench[b_name] if b_name else bench[b_id]
    out["release_date"] = pd.to_datetime(bench[b_date], errors="coerce").dt.date if b_date else ""
    out["source_type"] = np.where(bench[b_paper].notna(), "paper", "no_paper")
    out["venue"] = ""
    out["domain"] = ""
    for col in ["is_agentic", "language_scope", "construction", "expert_curated", "public_test_set"]:
        out[col] = ""
    out["lead_org"] = out["benchmark_id"].map(lead_org["institution"])
    out["lead_org_sector"] = out["benchmark_id"].map(sec)
    out["lead_country_iso3"] = out["benchmark_id"].map(lead_cty)
    out["hq_country_iso3"] = out["lead_country_iso3"]
    # a builder that appears among the benchmark's affiliations counts as its sponsor (self-built)
    norm = lambda x: "".join(ch for ch in str(x).lower() if ch.isalnum())  # noqa: E731
    bnames = {norm(n): n for n in builders["builder_id"]}
    spons = ba.assign(k=ba["institution"].map(norm)).query("k in @bnames").drop_duplicates("benchmark_id")
    out["sponsor_builder_id"] = out["benchmark_id"].map(dict(zip(spons["benchmark_id"], spons["k"].map(bnames))))
    out["funding_disclosed"] = ""
    out["coi_declared"] = ""
    out["score_ceiling"] = 100
    out["saturation_date"] = ""
    out["retired_date"] = ""
    out["url"] = bench[b_url] if b_url else ""
    out.to_csv(os.path.join(args.out, "benchmarks.csv"), index=False)

    pd.DataFrame(columns=["model_name", "builder_id", "benchmark_id", "eval_date", "score", "se", "source"]).to_csv(
        os.path.join(args.out, "independent_scores.csv"), index=False)

    miss_b = builders["hq_country_iso3"].isna().sum()
    miss_a = ba["country_iso3"].isna().sum()
    print(f"builders {len(builders)} ({miss_b} without a country code), releases {len(rel)}, "
          f"highlights {len(rr)}, benchmarks {len(out)} ({out['lead_country_iso3'].notna().sum()} with an origin), "
          f"author rows {len(ba)} ({miss_a} without a country code)")
    print("Note: the fuzzy self-built match (builder name among affiliations) needs a manual check;"
          " see sponsor_builder_id in benchmarks.csv.")
    if not m_date:
        print("No model release date column found: all releases set to 2025-12-31. Run main_analysis.py with --static-pool.")


if __name__ == "__main__":
    main()
