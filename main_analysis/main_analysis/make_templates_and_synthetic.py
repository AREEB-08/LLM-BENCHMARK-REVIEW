#!/usr/bin/env python3
"""
1) Writes the blank coding templates (templates/*.csv) and the country -> UN M49 table.
2) Writes a SYNTHETIC test data set (synthetic_data/) with known, injected effects,
   so you can check that main_analysis.py recovers them before using real data.

    python make_templates_and_synthetic.py

Injected effects in the synthetic data (what a correct analysis should find):
  - home-region bias in reporting: logit +0.7  (odds ratio about 2.0)
  - self-built benchmarks over-reported: logit +1.2 (odds ratio about 3.3)
  - builders behind the frontier report a benchmark less: logit -1.0
  - expert-curated benchmarks are harder, so they saturate later
  - self-reported scores exceed independent ones by 0.8 points on average
None of these numbers are findings. They exist only to test the code.
"""
import os
import warnings
warnings.filterwarnings("ignore")

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(2026)

# UN M49 regions and sub-regions (stable classification). World Bank income groups
# change every July 1, so wb_income is left blank: fill it from the current
# World Bank 'country and lending groups' file before the real analysis.
M49 = [
    ("USA", "United States", "Americas", "Northern America"),
    ("CAN", "Canada", "Americas", "Northern America"),
    ("MEX", "Mexico", "Americas", "Latin America and the Caribbean"),
    ("BRA", "Brazil", "Americas", "Latin America and the Caribbean"),
    ("ARG", "Argentina", "Americas", "Latin America and the Caribbean"),
    ("CHL", "Chile", "Americas", "Latin America and the Caribbean"),
    ("COL", "Colombia", "Americas", "Latin America and the Caribbean"),
    ("PER", "Peru", "Americas", "Latin America and the Caribbean"),
    ("GBR", "United Kingdom", "Europe", "Northern Europe"),
    ("IRL", "Ireland", "Europe", "Northern Europe"),
    ("SWE", "Sweden", "Europe", "Northern Europe"),
    ("NOR", "Norway", "Europe", "Northern Europe"),
    ("DNK", "Denmark", "Europe", "Northern Europe"),
    ("FIN", "Finland", "Europe", "Northern Europe"),
    ("EST", "Estonia", "Europe", "Northern Europe"),
    ("DEU", "Germany", "Europe", "Western Europe"),
    ("FRA", "France", "Europe", "Western Europe"),
    ("NLD", "Netherlands", "Europe", "Western Europe"),
    ("BEL", "Belgium", "Europe", "Western Europe"),
    ("CHE", "Switzerland", "Europe", "Western Europe"),
    ("AUT", "Austria", "Europe", "Western Europe"),
    ("LUX", "Luxembourg", "Europe", "Western Europe"),
    ("ITA", "Italy", "Europe", "Southern Europe"),
    ("ESP", "Spain", "Europe", "Southern Europe"),
    ("PRT", "Portugal", "Europe", "Southern Europe"),
    ("GRC", "Greece", "Europe", "Southern Europe"),
    ("SVN", "Slovenia", "Europe", "Southern Europe"),
    ("HRV", "Croatia", "Europe", "Southern Europe"),
    ("SRB", "Serbia", "Europe", "Southern Europe"),
    ("POL", "Poland", "Europe", "Eastern Europe"),
    ("CZE", "Czechia", "Europe", "Eastern Europe"),
    ("HUN", "Hungary", "Europe", "Eastern Europe"),
    ("ROU", "Romania", "Europe", "Eastern Europe"),
    ("BGR", "Bulgaria", "Europe", "Eastern Europe"),
    ("UKR", "Ukraine", "Europe", "Eastern Europe"),
    ("RUS", "Russian Federation", "Europe", "Eastern Europe"),
    ("CHN", "China", "Asia", "Eastern Asia"),
    ("HKG", "China, Hong Kong SAR", "Asia", "Eastern Asia"),
    ("TWN", "Taiwan (coded as Eastern Asia; not listed separately in M49)", "Asia", "Eastern Asia"),
    ("JPN", "Japan", "Asia", "Eastern Asia"),
    ("KOR", "Republic of Korea", "Asia", "Eastern Asia"),
    ("SGP", "Singapore", "Asia", "South-eastern Asia"),
    ("VNM", "Viet Nam", "Asia", "South-eastern Asia"),
    ("IDN", "Indonesia", "Asia", "South-eastern Asia"),
    ("MYS", "Malaysia", "Asia", "South-eastern Asia"),
    ("THA", "Thailand", "Asia", "South-eastern Asia"),
    ("PHL", "Philippines", "Asia", "South-eastern Asia"),
    ("IND", "India", "Asia", "Southern Asia"),
    ("PAK", "Pakistan", "Asia", "Southern Asia"),
    ("BGD", "Bangladesh", "Asia", "Southern Asia"),
    ("LKA", "Sri Lanka", "Asia", "Southern Asia"),
    ("NPL", "Nepal", "Asia", "Southern Asia"),
    ("IRN", "Iran (Islamic Republic of)", "Asia", "Southern Asia"),
    ("KAZ", "Kazakhstan", "Asia", "Central Asia"),
    ("UZB", "Uzbekistan", "Asia", "Central Asia"),
    ("ISR", "Israel", "Asia", "Western Asia"),
    ("TUR", "Türkiye", "Asia", "Western Asia"),
    ("SAU", "Saudi Arabia", "Asia", "Western Asia"),
    ("ARE", "United Arab Emirates", "Asia", "Western Asia"),
    ("QAT", "Qatar", "Asia", "Western Asia"),
    ("JOR", "Jordan", "Asia", "Western Asia"),
    ("EGY", "Egypt", "Africa", "Northern Africa"),
    ("MAR", "Morocco", "Africa", "Northern Africa"),
    ("TUN", "Tunisia", "Africa", "Northern Africa"),
    ("DZA", "Algeria", "Africa", "Northern Africa"),
    ("NGA", "Nigeria", "Africa", "Sub-Saharan Africa"),
    ("GHA", "Ghana", "Africa", "Sub-Saharan Africa"),
    ("SEN", "Senegal", "Africa", "Sub-Saharan Africa"),
    ("KEN", "Kenya", "Africa", "Sub-Saharan Africa"),
    ("ETH", "Ethiopia", "Africa", "Sub-Saharan Africa"),
    ("RWA", "Rwanda", "Africa", "Sub-Saharan Africa"),
    ("UGA", "Uganda", "Africa", "Sub-Saharan Africa"),
    ("TZA", "United Republic of Tanzania", "Africa", "Sub-Saharan Africa"),
    ("ZAF", "South Africa", "Africa", "Sub-Saharan Africa"),
    ("CMR", "Cameroon", "Africa", "Sub-Saharan Africa"),
    ("AUS", "Australia", "Oceania", "Australia and New Zealand"),
    ("NZL", "New Zealand", "Oceania", "Australia and New Zealand"),
]

TEMPLATES = {
    "benchmarks": ["benchmark_id", "name", "release_date", "source_type", "venue", "domain", "is_agentic",
                   "language_scope", "construction", "expert_curated", "public_test_set", "lead_org",
                   "lead_org_sector", "lead_country_iso3", "hq_country_iso3", "sponsor_builder_id",
                   "funding_disclosed", "coi_declared", "score_ceiling", "saturation_date", "retired_date", "url"],
    "benchmark_authors": ["benchmark_id", "author_order", "author_name", "institution", "ror_id",
                          "country_iso3", "sector"],
    "builders": ["builder_id", "name", "hq_country_iso3", "sector", "open_weights"],
    "releases": ["release_id", "builder_id", "model_name", "release_date", "artifact_type", "url"],
    "release_reports": ["release_id", "benchmark_id", "self_score", "self_se", "metric", "highlighted",
                        "scaffold_reported", "attempts_reported", "cost_reported", "ci_reported"],
    "independent_scores": ["model_name", "builder_id", "benchmark_id", "eval_date", "score", "se", "source"],
    "agentic_audit": ["benchmark_id", "abc_task_validity", "abc_outcome_validity", "abc_reporting",
                      "contamination_addressed", "code_released"],
    "screening_log": ["record_id", "source_db", "title", "duplicate", "ta_r1", "ta_r2", "ta_final",
                      "ft_r1", "ft_r2", "ft_final", "exclusion_code"],
    "coding_reliability": ["item_id", "field", "coder1", "coder2"],
}
EXAMPLES = {
    "benchmarks": ["EXAMPLE-B001", "SWE-bench", "2023-10-10", "peer_reviewed", "ICLR 2024", "coding", 1,
                   "english", "native", 1, 1, "Princeton University", "academia", "USA", "USA", "", 1, 0,
                   100, "", "", "https://arxiv.org/abs/2310.06770"],
    "benchmark_authors": ["EXAMPLE-B001", 1, "Carlos E. Jimenez", "Princeton University", "https://ror.org/00hx57361",
                          "USA", "academia"],
    "builders": ["EXAMPLE-OPENAI", "OpenAI", "USA", "industry", 0],
    "releases": ["EXAMPLE-R001", "EXAMPLE-OPENAI", "example-model-1", "2025-08-07", "system_card", "https://..."],
    "release_reports": ["EXAMPLE-R001", "EXAMPLE-B001", 74.9, "", "% resolved", 1, 1, 0, 0, 0],
    "independent_scores": ["example-model-1", "EXAMPLE-OPENAI", "EXAMPLE-B001", "2025-08-20", 72.0, 2.0,
                           "Epoch AI"],
    "agentic_audit": ["EXAMPLE-B001", 0.8, 0.6, 0.7, 1, 1],
    "screening_log": ["EXAMPLE-0001", "arXiv", "Title of record", 0, "include", "include", "include",
                      "include", "exclude", "include", ""],
    "coding_reliability": ["EXAMPLE-B001", "lead_country_iso3", "USA", "USA"],
}


def write_templates():
    tdir = os.path.join(HERE, "templates")
    os.makedirs(tdir, exist_ok=True)
    for name, cols in TEMPLATES.items():
        pd.DataFrame([EXAMPLES[name]], columns=cols).to_csv(os.path.join(tdir, f"{name}.csv"), index=False)
    c = pd.DataFrame(M49, columns=["iso3", "country", "m49_region", "m49_subregion"])
    c["wb_income"] = ""
    c.to_csv(os.path.join(tdir, "countries.csv"), index=False)
    return c


def sigmoid(x):
    return 1 / (1 + np.exp(-x))


def write_synthetic(countries):
    sdir = os.path.join(HERE, "synthetic_data")
    os.makedirs(sdir, exist_ok=True)
    with open(os.path.join(sdir, "SYNTHETIC.txt"), "w") as f:
        f.write("Synthetic data with injected effects. NOT RESULTS. For testing main_analysis.py only.\n")
    c = countries.copy()
    c["wb_income"] = np.where(c["iso3"].isin(["USA", "GBR", "DEU", "FRA", "JPN", "KOR", "SGP", "ARE", "CAN", "ISR",
                                              "CHE", "NLD", "SWE", "AUS"]), "SYNTH-high", "SYNTH-other")
    c.to_csv(os.path.join(sdir, "countries.csv"), index=False)

    # builders
    bl = pd.DataFrame([
        ("B_us1", "Alpha AI", "USA"), ("B_us2", "Beta Labs", "USA"), ("B_us3", "Gamma Research", "USA"),
        ("B_us4", "Delta Models", "USA"), ("B_us5", "Epsilon", "USA"), ("B_cn1", "Zeta AI", "CHN"),
        ("B_cn2", "Eta Tech", "CHN"), ("B_cn3", "Theta Labs", "CHN"), ("B_cn4", "Iota", "CHN"),
        ("B_fr1", "Kappa", "FRA"), ("B_gb1", "Lambda", "GBR"), ("B_ae1", "Mu Institute", "ARE"),
        ("B_in1", "Nu Bharat", "IND"), ("B_kr1", "Xi", "KOR")], columns=["builder_id", "name", "hq_country_iso3"])
    bl["sector"] = "industry"
    bl["open_weights"] = rng.integers(0, 2, len(bl))
    bl["skill"] = rng.normal(0, 0.5, len(bl))
    region = dict(zip(c["iso3"], c["m49_region"]))

    # benchmarks
    nb = 220
    lead_p = {"USA": .40, "CHN": .20, "GBR": .06, "DEU": .04, "FRA": .03, "IND": .05, "KOR": .03, "JPN": .03,
              "CAN": .03, "SGP": .02, "ARE": .02, "NGA": .02, "KEN": .01, "BRA": .02, "ISR": .02, "CHE": .02}
    isos, probs = list(lead_p), np.array(list(lead_p.values()))
    probs = probs / probs.sum()
    rel = pd.to_datetime("2020-01-01") + pd.to_timedelta(rng.integers(0, int(6.8 * 365), nb), unit="D")
    b = pd.DataFrame({"benchmark_id": [f"S{i:03d}" for i in range(nb)], "name": [f"SynthBench-{i}" for i in range(nb)],
                      "release_date": rel})
    b["lead_country_iso3"] = rng.choice(isos, nb, p=probs)
    b["hq_country_iso3"] = np.where(rng.random(nb) < 0.9, b["lead_country_iso3"], rng.choice(isos, nb, p=probs))
    b["source_type"] = rng.choice(["peer_reviewed", "preprint", "industry_blog", "leaderboard"], nb, p=[.5, .35, .1, .05])
    b["venue"] = ""
    b["domain"] = rng.choice(["knowledge", "reasoning", "coding", "math", "safety", "multilingual"], nb)
    yrs = (b["release_date"] - pd.Timestamp("2020-01-01")).dt.days / 365.25
    b["is_agentic"] = (rng.random(nb) < np.clip(0.03 + 0.06 * yrs, 0, 0.5)).astype(int)
    b["language_scope"] = rng.choice(["english", "multilingual", "non_english_single"], nb, p=[.7, .2, .1])
    b["construction"] = rng.choice(["native", "translated", "mixed"], nb, p=[.8, .12, .08])
    b["expert_curated"] = (rng.random(nb) < 0.4).astype(int)
    b["public_test_set"] = (rng.random(nb) < 0.8).astype(int)
    b["lead_org_sector"] = rng.choice(["academia", "industry", "nonprofit", "government"], nb, p=[.5, .35, .1, .05])
    b["lead_org"] = [f"Org-{i}" for i in range(nb)]
    b["sponsor_builder_id"] = ""
    for i in rng.choice(nb, 25, replace=False):  # self-built benchmarks
        same = bl[bl["hq_country_iso3"] == b.at[i, "lead_country_iso3"]]
        pick = same.sample(1, random_state=int(i)) if len(same) else bl.sample(1, random_state=int(i))
        b.at[i, "sponsor_builder_id"] = pick["builder_id"].iloc[0]
        b.at[i, "lead_org"] = pick["name"].iloc[0]
        b.at[i, "lead_org_sector"] = "industry"
    b["funding_disclosed"] = (rng.random(nb) < 0.5).astype(int)
    b["coi_declared"] = (rng.random(nb) < 0.2).astype(int)
    b["score_ceiling"] = 100
    b["saturation_date"] = ""
    b["retired_date"] = ""
    b["url"] = ""
    b["difficulty"] = 0.9 * yrs + rng.normal(0, 1.0, nb) + 0.8 * b["expert_curated"] + 1.0
    b["popularity"] = rng.normal(0, 1, nb)
    # community stops using a benchmark 1.5-6 years after release (tests the retirement rule)
    b["abandon"] = b["release_date"] + pd.to_timedelta((rng.uniform(1.5, 6.0, nb) * 365).astype(int), unit="D")

    # authors
    arows = []
    for _, r in b.iterrows():
        for j in range(rng.integers(2, 9)):
            iso = r["lead_country_iso3"] if rng.random() < 0.75 else rng.choice(isos, p=probs)
            arows.append([r["benchmark_id"], j + 1, f"Author {r['benchmark_id']}-{j}", f"Inst-{iso}-{rng.integers(1, 6)}",
                          "", iso, rng.choice(["academia", "industry", "nonprofit"], p=[.6, .3, .1])])
    a = pd.DataFrame(arows, columns=TEMPLATES["benchmark_authors"])

    # releases
    rrows = []
    for _, br in bl.iterrows():
        n = rng.integers(6, 15)
        dates = sorted(pd.to_datetime("2022-03-01") + pd.to_timedelta(rng.integers(0, int(4.7 * 365), n), unit="D"))
        for k, dt in enumerate(dates):
            rrows.append([f"{br['builder_id']}-R{k:02d}", br["builder_id"], f"{br['name'].split()[0].lower()}-{k}",
                          dt.date().isoformat(), "tech_report", ""])
    r = pd.DataFrame(rrows, columns=TEMPLATES["releases"])
    r["release_date"] = pd.to_datetime(r["release_date"])

    def true_score(skill, t, bench):
        ab = 0.9 * (t - pd.Timestamp("2020-01-01")).days / 365.25 + skill
        return 100 * sigmoid(ab - bench["difficulty"])

    # frontier (best other-builder true score) used for the 'behind' effect
    reports, indep = [], []
    bidx = b.set_index("benchmark_id")
    sk = dict(zip(bl["builder_id"], bl["skill"]))
    last_rep = {}
    r = r.sort_values(["builder_id", "release_date"]).reset_index(drop=True)
    for _, rel_ in r.iterrows():
        t, bid = rel_["release_date"], rel_["builder_id"]
        pool = b[(b["release_date"] < t) & (b["abandon"] > t)]
        for _, bench in pool.iterrows():
            same = int(region.get(bench["lead_country_iso3"]) == region.get(bl.set_index("builder_id").at[bid, "hq_country_iso3"]))
            self_b = int(bench["sponsor_builder_id"] == bid)
            mine = true_score(sk[bid], t, bench)
            best_other = max(true_score(s, t, bench) for b2, s in sk.items() if b2 != bid)
            behind = int(best_other - mine > 1.0)
            prev = last_rep.get((bid, bench["benchmark_id"]), 0)
            lp = (-2.6 + 0.7 * same + 1.2 * self_b - 1.0 * behind + 0.6 * bench["popularity"]
                  + 0.3 * bench["is_agentic"] + 3.0 * prev)
            hit = rng.random() < sigmoid(lp)
            last_rep[(bid, bench["benchmark_id"])] = int(hit)
            if hit:
                se = 1.0
                ind_score = float(np.clip(mine + rng.normal(0, se), 0, 100))
                self_score = float(np.clip(ind_score + 0.8 + rng.normal(0, 1.0), 0, 100))
                ag = bench["is_agentic"] == 1
                reports.append([rel_["release_id"], bench.name if False else bench["benchmark_id"], round(self_score, 1),
                                "", "accuracy", 1,
                                int(rng.random() < .7) if ag else "", int(rng.random() < .4) if ag else "",
                                int(rng.random() < .2) if ag else "", int(rng.random() < .15) if ag else ""])
                if rng.random() < 0.5:
                    indep.append([rel_["model_name"], bid, bench["benchmark_id"],
                                  (t + pd.Timedelta(days=int(rng.integers(5, 60)))).date().isoformat(),
                                  round(ind_score, 1), se, rng.choice(["Epoch AI", "HELM", "HAL"])])
    rr = pd.DataFrame(reports, columns=TEMPLATES["release_reports"])
    ind = pd.DataFrame(indep, columns=TEMPLATES["independent_scores"])

    # extra independent leaderboard runs so saturation can be observed between releases
    extra = []
    for _, bench in b.iterrows():
        for q in pd.date_range(max(bench["release_date"], pd.Timestamp("2021-01-01")),
                               min(bench["abandon"], pd.Timestamp("2026-11-30")), freq="90D"):
            for b2, s in list(sk.items())[:: 3]:
                extra.append([f"leader-{b2}-{q.date()}", b2, bench["benchmark_id"], q.date().isoformat(),
                              round(float(np.clip(true_score(s, q, bench) + rng.normal(0, 1), 0, 100)), 1), 1.0,
                              "Leaderboard"])
    ind = pd.concat([ind, pd.DataFrame(extra, columns=TEMPLATES["independent_scores"])], ignore_index=True)

    ag = b[b["is_agentic"] == 1]
    aud = pd.DataFrame({"benchmark_id": ag["benchmark_id"],
                        "abc_task_validity": rng.choice([0.6, 0.8, 1.0], len(ag)),
                        "abc_outcome_validity": rng.choice([0.5, 0.75, 1.0], len(ag), p=[.3, .4, .3]),
                        "abc_reporting": rng.choice([0.4, 0.6, 0.8, 1.0], len(ag)),
                        "contamination_addressed": rng.integers(0, 2, len(ag)),
                        "code_released": rng.integers(0, 2, len(ag))})

    n = 2400
    s = pd.DataFrame({"record_id": [f"REC{i:05d}" for i in range(n)],
                      "source_db": rng.choice(["arXiv", "IEEE Xplore", "ACM DL", "Scopus", "Springer", "OpenReview",
                                               "ACL Anthology", "Google Scholar"], n),
                      "title": ""})
    s["duplicate"] = (rng.random(n) < 0.25).astype(int)
    ta = np.where(rng.random(n) < 0.15, "include", "exclude")
    s["ta_final"] = ta
    s["ta_r1"] = ta
    s["ta_r2"] = np.where(rng.random(n) < 0.93, ta, np.where(ta == "include", "exclude", "include"))
    ft = np.where(rng.random(n) < 0.6, "include", "exclude")
    s["ft_final"] = np.where(ta == "include", ft, "")
    s["ft_r1"] = s["ft_final"]
    s["ft_r2"] = np.where((ta == "include") & (rng.random(n) < 0.1),
                          np.where(ft == "include", "exclude", "include"), s["ft_final"])
    s["exclusion_code"] = np.where((ta == "include") & (ft == "exclude"),
                                   rng.choice(["EC-1", "EC-2", "EC-3", "EC-4", "EC-5"], n), "")

    crow = []
    for field, cats in [("lead_country_iso3", isos), ("lead_org_sector", ["academia", "industry", "nonprofit"]),
                        ("construction", ["native", "translated", "mixed"]), ("is_agentic", ["0", "1"])]:
        for i in range(60):
            v = rng.choice(cats)
            crow.append([f"S{i:03d}", field, v, v if rng.random() < 0.9 else rng.choice(cats)])
    cr = pd.DataFrame(crow, columns=TEMPLATES["coding_reliability"])

    b[TEMPLATES["benchmarks"]].to_csv(os.path.join(sdir, "benchmarks.csv"), index=False)
    a.to_csv(os.path.join(sdir, "benchmark_authors.csv"), index=False)
    bl[TEMPLATES["builders"]].to_csv(os.path.join(sdir, "builders.csv"), index=False)
    r.to_csv(os.path.join(sdir, "releases.csv"), index=False)
    rr.to_csv(os.path.join(sdir, "release_reports.csv"), index=False)
    ind.to_csv(os.path.join(sdir, "independent_scores.csv"), index=False)
    aud.to_csv(os.path.join(sdir, "agentic_audit.csv"), index=False)
    s.to_csv(os.path.join(sdir, "screening_log.csv"), index=False)
    cr.to_csv(os.path.join(sdir, "coding_reliability.csv"), index=False)
    print(f"synthetic: {len(b)} benchmarks, {len(r)} releases, {len(rr)} reports, {len(ind)} independent scores")


if __name__ == "__main__":
    write_synthetic(write_templates())
    print("templates/ and synthetic_data/ written")
