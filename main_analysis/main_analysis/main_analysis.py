#!/usr/bin/env python3
"""
Main analysis for the systematic review
"Who Builds the Yardstick? Geography, adoption, life cycle and selective
reporting of LLM and agent benchmarks (2020-2026)".

It reads the CSV files your team codes (see templates/ and README.md) and
produces every table, figure and number that Section VII and Supplementary S4 of the paper
need, for RQ1-RQ5, plus PRISMA counts and inter-coder reliability.

    python main_analysis.py --data-dir coded_data --out results

No GPU, no model runs: everything is computed from coded literature data.
If the data folder contains a file named SYNTHETIC.txt, every output is
stamped "SYNTHETIC DATA - NOT RESULTS".
"""
import argparse
import json
import os
import re
import sys
import warnings
from datetime import timedelta

import numpy as np
import pandas as pd
from scipy import stats

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

warnings.filterwarnings("ignore", category=FutureWarning)
warnings.filterwarnings("ignore", category=RuntimeWarning)
warnings.filterwarnings("ignore", category=DeprecationWarning)

# --------------------------------------------------------------------------
# Settings you may want to change (also exposed as command-line options)
# --------------------------------------------------------------------------
RETIRE_DAYS = 365          # no report for 12 months = retired (paper, Sec. V-C)
ACTIVE_POOL_DAYS = 365     # benchmark is a candidate if anyone reported it in the prior year
SAT_FRAC = 0.95            # 'ceiling' rule: frontier >= 95% of ceiling
SPREAD_WINDOW_DAYS = 180   # 'spread' rule: window for recent models
SPREAD_TOPK = 5            # 'spread' rule: top-k models compared
BEHIND_MARGIN = 1.0        # RQ4a: points below the frontier that count as 'behind'
DEFAULT_SE = 1.0           # RQ4c: SE (points) used when a score has no SE
REFERENCE_REGION = "Americas"

COLORS = ["#2a6f97", "#e07a5f", "#81b29a", "#f2cc8f", "#6d597a", "#9a8c98",
          "#3d405b", "#b56576", "#457b9d", "#a8dadc"]

REQUIRED = {
    "countries": ["iso3", "country", "m49_region", "m49_subregion", "wb_income"],
    "benchmarks": ["benchmark_id", "name", "release_date", "source_type", "domain",
                   "is_agentic", "construction", "expert_curated", "public_test_set",
                   "lead_org", "lead_org_sector", "lead_country_iso3", "hq_country_iso3",
                   "sponsor_builder_id", "score_ceiling", "saturation_date", "retired_date"],
    "benchmark_authors": ["benchmark_id", "author_order", "author_name", "institution",
                          "country_iso3", "sector"],
    "builders": ["builder_id", "name", "hq_country_iso3", "sector"],
    "releases": ["release_id", "builder_id", "model_name", "release_date"],
    "release_reports": ["release_id", "benchmark_id", "self_score", "self_se",
                        "scaffold_reported", "attempts_reported", "cost_reported",
                        "ci_reported"],
    "independent_scores": ["model_name", "benchmark_id", "eval_date", "score", "se", "source"],
}
OPTIONAL = {
    "agentic_audit": ["benchmark_id", "abc_task_validity", "abc_outcome_validity",
                      "abc_reporting", "contamination_addressed", "code_released"],
    "screening_log": ["record_id", "source_db", "duplicate", "ta_r1", "ta_r2",
                      "ta_final", "ft_r1", "ft_r2", "ft_final", "exclusion_code"],
    "coding_reliability": ["item_id", "field", "coder1", "coder2"],
}


# --------------------------------------------------------------------------
# Helpers
# --------------------------------------------------------------------------
class Report:
    """Collects the numbers that go into the paper, in Markdown."""

    def __init__(self, out, synthetic):
        self.out, self.synthetic, self.lines = out, synthetic, []
        if synthetic:
            self.lines += ["> **SYNTHETIC DATA - NOT RESULTS.** These numbers only test the code.", ""]

    def h(self, text):
        self.lines += ["", f"## {text}", ""]

    def p(self, text):
        self.lines.append(text)

    def table(self, df, floatfmt=3):
        if df is None or len(df) == 0:
            self.p("_(no rows)_")
            return
        d = df.copy()
        for c in d.columns:
            if pd.api.types.is_float_dtype(d[c]):
                d[c] = d[c].round(floatfmt)
        cols = [str(c) for c in d.columns]
        self.lines.append("| " + " | ".join(cols) + " |")
        self.lines.append("|" + "---|" * len(cols))
        for _, r in d.iterrows():
            self.lines.append("| " + " | ".join("" if pd.isna(v) else str(v) for v in r) + " |")
        self.lines.append("")

    def save(self):
        with open(os.path.join(self.out, "RESULTS.md"), "w") as f:
            f.write("# Results for Section VII and Supplementary S4\n\n" + "\n".join(self.lines) + "\n")


def stamp(fig, synthetic):
    if synthetic:
        fig.text(0.5, 0.5, "SYNTHETIC DATA - NOT RESULTS", ha="center", va="center",
                 fontsize=22, color="red", alpha=0.25, rotation=25)


def save_csv(df, out, name, synthetic):
    path = os.path.join(out, "tables", name)
    df.to_csv(path, index=False)
    if synthetic:
        with open(path, "a") as f:
            f.write("# SYNTHETIC DATA - NOT RESULTS\n")


def read(data_dir, name, cols, required=True):
    path = os.path.join(data_dir, f"{name}.csv")
    if not os.path.exists(path):
        if required:
            sys.exit(f"Missing {path}. Copy templates/{name}.csv and fill it in.")
        return None
    df = pd.read_csv(path, comment="#", dtype=str, keep_default_na=True)
    df.columns = [c.strip() for c in df.columns]
    miss = [c for c in cols if c not in df.columns]
    if miss:
        sys.exit(f"{name}.csv is missing columns: {miss}")
    df = df[~df.iloc[:, 0].astype(str).str.startswith("EXAMPLE")]
    return df


def to_num(s):
    return pd.to_numeric(s, errors="coerce")


def to_bool(s):
    return s.astype(str).str.strip().str.lower().isin(["1", "true", "yes", "y"]).astype(int)


def to_date(s):
    return pd.to_datetime(s, errors="coerce")


def norm(name):
    s = re.sub(r"[^a-z0-9 ]", " ", str(name).lower())
    s = re.sub(r"\b(inc|ltd|llc|corp|corporation|co|company|ai|labs?|research|technologies|group)\b", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def wilson(k, n, z=1.96):
    if n == 0:
        return (np.nan, np.nan, np.nan)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (p, max(0, c - h), min(1, c + h))


def gini(x):
    x = np.sort(np.asarray(x, dtype=float))
    x = x[x > 0]
    if len(x) == 0:
        return np.nan
    n = len(x)
    return float((2 * np.arange(1, n + 1) - n - 1).dot(x) / (n * x.sum()))


def cohen_kappa(a, b):
    a, b = pd.Series(a).astype(str), pd.Series(b).astype(str)
    cats = sorted(set(a) | set(b))
    n = len(a)
    if n == 0:
        return np.nan
    po = (a.values == b.values).mean()
    pe = sum((a == c).mean() * (b == c).mean() for c in cats)
    return np.nan if pe == 1 else (po - pe) / (1 - pe)


def kripp_alpha_nominal(a, b):
    """Krippendorff's alpha, nominal data, two coders, no missing values."""
    vals = pd.concat([pd.Series(a).astype(str), pd.Series(b).astype(str)])
    cats = sorted(vals.unique())
    idx = {c: i for i, c in enumerate(cats)}
    o = np.zeros((len(cats), len(cats)))
    for x, y in zip(pd.Series(a).astype(str), pd.Series(b).astype(str)):
        o[idx[x], idx[y]] += 1
        o[idx[y], idx[x]] += 1
    n_c = o.sum(axis=1)
    n = n_c.sum()
    if n <= 1:
        return np.nan
    do = (o.sum() - np.trace(o)) / n
    de = (n * n - (n_c ** 2).sum()) / (n * (n - 1))
    return np.nan if de == 0 else 1 - do / de


def clean_formula(df, formula):
    """Drop right-hand-side terms that do not vary (e.g. a field nobody coded yet)."""
    lhs, rhs = formula.split("~")
    keep = [t.strip() for t in rhs.split("+") if t.strip() in df.columns and df[t.strip()].nunique(dropna=True) > 1]
    dropped = [t.strip() for t in rhs.split("+") if t.strip() not in keep]
    if dropped:
        print(f"  dropping constant or missing terms: {dropped}")
    return f"{lhs.strip()} ~ " + (" + ".join(keep) if keep else "1")


def gee_logit(df, formula, group, label):
    """Population-averaged logistic model: GEE with independence working correlation and
    robust (sandwich) standard errors clustered by `group`. Independence keeps the estimate
    a plain marginal effect even when the true correlation structure is unknown."""
    import statsmodels.api as sm
    import statsmodels.formula.api as smf
    df = df.dropna(subset=[c for c in re.findall(r"[A-Za-z_]+", formula) if c in df.columns])
    formula = clean_formula(df, formula)
    m = None
    try:
        m = smf.gee(formula, groups=group, data=df, family=sm.families.Binomial(),
                    cov_struct=sm.cov_struct.Independence()).fit()
        if not np.all(np.isfinite(m.params)) or not np.all(np.isfinite(m.bse)):
            raise ValueError("non-finite estimates")
    except Exception as e:  # noqa: BLE001
        print(f"  [{label}] GEE failed ({e}); using logit with cluster-robust SE instead")
        m = smf.logit(formula, data=df).fit(disp=0, cov_type="cluster",
                                            cov_kwds={"groups": pd.factorize(df[group])[0]})
    ci = m.conf_int()
    res = pd.DataFrame({
        "term": m.params.index,
        "odds_ratio": np.exp(m.params.values),
        "ci_low": np.exp(ci.iloc[:, 0].values),
        "ci_high": np.exp(ci.iloc[:, 1].values),
        "p_value": m.pvalues.values,
    })
    res.insert(0, "model", label)
    return res


# --------------------------------------------------------------------------
# Load and prepare
# --------------------------------------------------------------------------
def load_all(data_dir):
    d = {k: read(data_dir, k, v) for k, v in REQUIRED.items()}
    for k, v in OPTIONAL.items():
        d[k] = read(data_dir, k, v, required=False)

    c = d["countries"].copy()
    c["iso3"] = c["iso3"].str.upper().str.strip()
    d["countries"] = c

    b = d["benchmarks"].copy()
    b["release_date"] = to_date(b["release_date"])
    b["saturation_date"] = to_date(b["saturation_date"])
    b["retired_date"] = to_date(b["retired_date"])
    for col in ["is_agentic", "expert_curated", "public_test_set"]:
        b[col] = to_bool(b[col])
    b["score_ceiling"] = to_num(b["score_ceiling"]).fillna(100.0)
    for col in ["lead_country_iso3", "hq_country_iso3"]:
        b[col] = b[col].str.upper().str.strip()
    b = b.merge(c.add_prefix("lead_"), left_on="lead_country_iso3", right_on="lead_iso3", how="left")
    d["benchmarks"] = b

    a = d["benchmark_authors"].copy()
    a["country_iso3"] = a["country_iso3"].str.upper().str.strip()
    d["benchmark_authors"] = a.merge(c, left_on="country_iso3", right_on="iso3", how="left")

    bl = d["builders"].copy()
    bl["hq_country_iso3"] = bl["hq_country_iso3"].str.upper().str.strip()
    d["builders"] = bl.merge(c.add_prefix("b_"), left_on="hq_country_iso3", right_on="b_iso3", how="left")

    r = d["releases"].copy()
    r["release_date"] = to_date(r["release_date"])
    d["releases"] = r.merge(d["builders"], on="builder_id", how="left")

    rr = d["release_reports"].copy()
    rr["self_score"] = to_num(rr["self_score"])
    rr["self_se"] = to_num(rr["self_se"])
    d["release_reports"] = rr

    ind = d["independent_scores"].copy()
    ind["eval_date"] = to_date(ind["eval_date"])
    ind["score"] = to_num(ind["score"])
    ind["se"] = to_num(ind["se"])
    d["independent_scores"] = ind

    unknown = sorted(set(b["lead_country_iso3"].dropna()) | set(a["country_iso3"].dropna())
                     | set(bl["hq_country_iso3"].dropna()) - set(c["iso3"]))
    unknown = [u for u in unknown if u not in set(c["iso3"])]
    if unknown:
        print(f"WARNING: country codes not in countries.csv (region will be blank): {unknown}")
    return d


# --------------------------------------------------------------------------
# Reliability and PRISMA
# --------------------------------------------------------------------------
def prisma_and_reliability(d, rep, out, syn):
    rep.h("PRISMA flow and reliability")
    s = d.get("screening_log")
    if s is not None and len(s):
        s = s.copy()
        s["duplicate"] = to_bool(s["duplicate"])
        ident = s.groupby("source_db").size().rename("identified").reset_index()
        save_csv(ident, out, "prisma_identified_by_source.csv", syn)
        nd = s[s["duplicate"] == 0]
        ta_in = nd[nd["ta_final"].str.lower().eq("include")]
        ft_in = ta_in[ta_in["ft_final"].str.lower().eq("include")]
        ft_ex = ta_in[ta_in["ft_final"].str.lower().eq("exclude")]
        reasons = ft_ex["exclusion_code"].value_counts().rename_axis("reason").reset_index(name="n")
        counts = pd.DataFrame([
            ["Records identified", len(s)],
            ["Duplicates removed", int(s["duplicate"].sum())],
            ["Records screened (title/abstract)", len(nd)],
            ["Excluded at title/abstract", int(nd["ta_final"].str.lower().eq("exclude").sum())],
            ["Full texts assessed", len(ta_in)],
            ["Full texts excluded", len(ft_ex)],
            ["Studies included", len(ft_in)],
        ], columns=["stage", "n"])
        save_csv(counts, out, "prisma_counts.csv", syn)
        save_csv(reasons, out, "prisma_fulltext_exclusion_reasons.csv", syn)
        rep.p("Fig. 3 (PRISMA) counts:")
        rep.table(counts)
        rep.table(ident)
        rep.p("Full-text exclusion reasons:")
        rep.table(reasons)
        for stage in ["ta", "ft"]:
            sub = nd.dropna(subset=[f"{stage}_r1", f"{stage}_r2"])
            if len(sub):
                k = cohen_kappa(sub[f"{stage}_r1"].str.lower(), sub[f"{stage}_r2"].str.lower())
                rep.p(f"- Screening agreement ({'title/abstract' if stage == 'ta' else 'full text'}): "
                      f"Cohen's kappa = {k:.2f} on {len(sub)} double-screened records.")
    else:
        rep.p("_screening_log.csv not supplied: PRISMA counts skipped._")

    cr = d.get("coding_reliability")
    if cr is not None and len(cr):
        rows = []
        for field, g in cr.groupby("field"):
            g = g.dropna(subset=["coder1", "coder2"])
            rows.append([field, len(g), (g["coder1"] == g["coder2"]).mean(),
                         cohen_kappa(g["coder1"], g["coder2"]), kripp_alpha_nominal(g["coder1"], g["coder2"])])
        rel = pd.DataFrame(rows, columns=["field", "n_items", "pct_agreement", "cohen_kappa", "kripp_alpha"])
        save_csv(rel, out, "coding_reliability.csv", syn)
        rep.p("Coding reliability by field (Section IV):")
        rep.table(rel)
    else:
        rep.p("_coding_reliability.csv not supplied: reliability skipped._")


# --------------------------------------------------------------------------
# RQ1: who builds benchmarks, where
# --------------------------------------------------------------------------
def author_weights(a):
    """Fractional counting: 1 per benchmark, split over authors, then over each author's affiliations."""
    a = a.copy()
    n_auth = a.groupby("benchmark_id")["author_name"].transform("nunique")
    n_aff = a.groupby(["benchmark_id", "author_name"])["author_name"].transform("size")
    a["w"] = 1.0 / (n_auth * n_aff)
    return a


def rq1(d, rep, out, syn):
    rep.h("RQ1 - Geography and sector of benchmark builders")
    a = author_weights(d["benchmark_authors"])
    b = d["benchmarks"]
    nb = b["benchmark_id"].nunique()
    rep.p(f"Benchmarks coded: {nb}; author-affiliation rows: {len(a)}; "
          f"countries: {a['country_iso3'].nunique()}.")

    full = (a.dropna(subset=["country_iso3"]).drop_duplicates(["benchmark_id", "country_iso3"])
            .groupby(["country_iso3", "country"]).size().rename("full_count"))
    frac = a.groupby(["country_iso3", "country"])["w"].sum().rename("fractional_count")
    ct = pd.concat([full, frac], axis=1).fillna(0).reset_index()
    ct["fractional_share_pct"] = 100 * ct["fractional_count"] / ct["fractional_count"].sum()
    ct["full_share_of_benchmarks_pct"] = 100 * ct["full_count"] / nb
    ct = ct.sort_values("fractional_count", ascending=False)
    save_csv(ct, out, "rq1_countries.csv", syn)

    reg = a.groupby(["m49_region", "m49_subregion"], dropna=False)["w"].sum().rename("fractional_count").reset_index()
    reg["share_pct"] = 100 * reg["fractional_count"] / reg["fractional_count"].sum()
    reg = reg.sort_values("fractional_count", ascending=False)
    save_csv(reg, out, "rq1_regions_table_VIII.csv", syn)

    inc = a.groupby(a["wb_income"].fillna("not coded"))["w"].sum().rename("fractional_count").reset_index()
    inc["share_pct"] = 100 * inc["fractional_count"] / inc["fractional_count"].sum()
    save_csv(inc, out, "rq1_income_groups.csv", syn)

    sec = a.groupby(a["sector"].fillna("not coded"))["w"].sum().rename("fractional_count").reset_index()
    sec["share_pct"] = 100 * sec["fractional_count"] / sec["fractional_count"].sum()
    save_csv(sec, out, "rq1_sectors.csv", syn)

    shares = ct["fractional_share_pct"].values / 100
    hhi = float((shares ** 2).sum())
    top5 = float(np.sort(shares)[::-1][:5].sum() * 100)
    g = gini(ct["fractional_count"].values)
    conc = pd.DataFrame([["HHI (country, fractional)", hhi], ["Top-5 country share (%)", top5],
                         ["Gini across contributing countries", g],
                         ["Countries contributing", int((ct["fractional_count"] > 0).sum())]],
                        columns=["indicator", "value"])
    save_csv(conc, out, "rq1_concentration.csv", syn)

    # lead country vs HQ country agreement (two country fields)
    bb = b.dropna(subset=["lead_country_iso3", "hq_country_iso3"])
    agree = (bb["lead_country_iso3"] == bb["hq_country_iso3"]).mean() if len(bb) else np.nan

    # by year and region
    a2 = a.merge(b[["benchmark_id", "release_date"]], on="benchmark_id", how="left")
    a2["year"] = a2["release_date"].dt.year
    yr = a2.pivot_table(index="year", columns="m49_region", values="w", aggfunc="sum").fillna(0)
    yr_share = 100 * yr.div(yr.sum(axis=1), axis=0)
    save_csv(yr_share.reset_index(), out, "rq1_region_share_by_year.csv", syn)

    rep.p("Table S4b (fractional counting, M49 regions):")
    rep.table(reg)
    rep.p("Top 10 countries:")
    rep.table(ct.head(10)[["country", "full_count", "fractional_count", "fractional_share_pct"]])
    rep.p(f"- Concentration: HHI = {hhi:.3f}; top-5 countries hold {top5:.1f}% of fractional credit; "
          f"Gini = {g:.2f}.")
    rep.p(f"- Lead-author country equals lead-organisation HQ country for {100 * agree:.1f}% of benchmarks "
          f"(n = {len(bb)}); the rest are cross-border builds.")
    rep.p("Sectors:")
    rep.table(sec)
    rep.p("World Bank income groups:")
    rep.table(inc)

    fig, ax = plt.subplots(1, 2, figsize=(12, 4.5))
    top = ct.head(15).iloc[::-1]
    ax[0].barh(top["country"], top["fractional_share_pct"], color=COLORS[0])
    ax[0].set_xlabel("Share of benchmarks (fractional counting, %)")
    ax[0].set_title("Top 15 countries")
    bottom = np.zeros(len(yr_share))
    for i, col in enumerate(yr_share.columns):
        ax[1].bar(yr_share.index.astype(int).astype(str), yr_share[col], bottom=bottom,
                  color=COLORS[i % len(COLORS)], label=str(col))
        bottom += yr_share[col].values
    ax[1].set_ylabel("% of benchmarks released that year")
    ax[1].set_title("M49 region share by release year")
    ax[1].legend(fontsize=8, frameon=False, bbox_to_anchor=(1, 1))
    fig.tight_layout()
    stamp(fig, syn)
    fig.savefig(os.path.join(out, "figures", "fig_rq1_geography.png"), dpi=200)
    plt.close(fig)
    return ct


# --------------------------------------------------------------------------
# RQ2 and RQ4b: which benchmarks builders report (risk-set design)
# --------------------------------------------------------------------------
def build_risk_set(d, static_pool=False):
    """One row per (release, candidate benchmark). Candidates: benchmarks that other builders
    reported in the prior year (or, with static_pool, in the whole window), plus those reported."""
    b, r, rr = d["benchmarks"], d["releases"], d["release_reports"]
    rep_dates = rr.merge(r[["release_id", "builder_id", "release_date"]], on="release_id", how="left")
    rows = []
    for _, rel in r.dropna(subset=["release_date"]).iterrows():
        t = rel["release_date"]
        if static_pool:
            prior = rep_dates
        else:
            prior = rep_dates[(rep_dates["release_date"] < t) &
                              (rep_dates["release_date"] >= t - timedelta(days=ACTIVE_POOL_DAYS))]
        others = prior[prior["builder_id"] != rel["builder_id"]]
        pop = others.groupby("benchmark_id")["builder_id"].nunique()
        reported = set(rr.loc[rr["release_id"] == rel["release_id"], "benchmark_id"])
        released = set(b.loc[b["release_date"].isna() | (b["release_date"] <= t), "benchmark_id"])
        cand = (set(prior["benchmark_id"]) | reported) & released
        cand |= reported
        for k in cand:
            rows.append((rel["release_id"], rel["builder_id"], t, k, int(k in reported), int(pop.get(k, 0))))
    rs = pd.DataFrame(rows, columns=["release_id", "builder_id", "release_date", "benchmark_id",
                                     "reported", "n_other_builders_prior_year"])
    bcols = ["benchmark_id", "release_date", "is_agentic", "lead_org", "lead_country_iso3",
             "lead_m49_region", "lead_m49_subregion", "sponsor_builder_id", "expert_curated"]
    rs = rs.merge(b[bcols].rename(columns={"release_date": "bench_date"}), on="benchmark_id", how="left")
    bl = d["builders"][["builder_id", "name", "hq_country_iso3", "b_m49_region", "b_m49_subregion"]]
    rs = rs.merge(bl, on="builder_id", how="left")
    rs["same_country"] = (rs["lead_country_iso3"] == rs["hq_country_iso3"]).astype(int)
    rs["same_region"] = (rs["lead_m49_region"] == rs["b_m49_region"]).astype(int)
    rs["same_subregion"] = (rs["lead_m49_subregion"] == rs["b_m49_subregion"]).astype(int)
    rs["self_built"] = ((rs["sponsor_builder_id"].fillna("") == rs["builder_id"]) |
                        (rs["lead_org"].map(norm) == rs["name"].map(norm))).astype(int)
    rs["bench_age_years"] = ((rs["release_date"] - rs["bench_date"]).dt.days / 365.25).fillna(0)
    rs["log_popularity"] = np.log1p(rs["n_other_builders_prior_year"])
    return rs


def permutation_home_bias(rs, n_perm, seed=7):
    """Builder-level test: permute builders' HQ regions, recompute mean excess home share."""
    rng = np.random.default_rng(seed)
    builders = rs[["builder_id", "b_m49_region"]].drop_duplicates("builder_id")

    def stat(region_map):
        x = rs.assign(br=rs["builder_id"].map(region_map))
        x["home"] = (x["lead_m49_region"] == x["br"]).astype(int)
        g = x.groupby("builder_id").apply(
            lambda z: z.loc[z["reported"] == 1, "home"].mean() - z["home"].mean())
        return float(g.mean())

    obs_map = dict(zip(builders["builder_id"], builders["b_m49_region"]))
    obs = stat(obs_map)
    regions = builders["b_m49_region"].to_numpy()
    null = []
    for _ in range(n_perm):
        null.append(stat(dict(zip(builders["builder_id"], rng.permutation(regions)))))
    null = np.array(null)
    p = (1 + (null >= obs).sum()) / (1 + n_perm)
    return obs, p


def rq2_rq4b(d, rep, out, syn, n_perm, static_pool=False):
    rep.h("RQ2 - Home bias in adoption, and RQ4b - over-reporting of self-built benchmarks")
    rs = build_risk_set(d, static_pool)
    if static_pool:
        rep.p("_Static candidate pool: every benchmark any other builder reported in the window._")
    save_csv(rs, out, "rq2_risk_set.csv", syn)
    rep.p(f"Risk set: {len(rs)} release x candidate-benchmark pairs from {rs['release_id'].nunique()} releases "
          f"by {rs['builder_id'].nunique()} builders; {int(rs['reported'].sum())} reported.")

    # who uses whose yardstick: builder region x benchmark origin region
    rep_only = rs[rs["reported"] == 1]
    mat = pd.crosstab(rep_only["b_m49_region"], rep_only["lead_m49_region"], normalize="index") * 100
    save_csv(mat.reset_index(), out, "rq2_builder_region_by_origin_region.csv", syn)
    pool = pd.crosstab(rs["b_m49_region"], rs["lead_m49_region"], normalize="index") * 100
    rep.p("Share of reported benchmarks by origin region (rows: builder HQ region, %):")
    rep.table(mat.reset_index(), 1)
    rep.p("Same, for the candidate pool (what builders could have reported, %):")
    rep.table(pool.reset_index(), 1)

    form = ("reported ~ same_region + self_built + is_agentic + expert_curated + "
            "bench_age_years + log_popularity")
    res = gee_logit(rs.dropna(subset=["same_region"]), form, "builder_id", "RQ2/RQ4b GEE (builder clusters)")
    res2 = gee_logit(rs, form.replace("same_region", "same_country"), "builder_id", "RQ2 robustness: same country")
    res3 = gee_logit(rs, form.replace("same_region", "same_subregion"), "builder_id", "RQ2 robustness: same M49 sub-region")
    allres = pd.concat([res, res2, res3])

    # random intercepts for builder and benchmark (variational Bayes), as in Section V
    try:
        from statsmodels.genmod.bayes_mixed_glm import BinomialBayesMixedGLM
        vc = {"builder": "0 + C(builder_id)", "benchmark": "0 + C(benchmark_id)"}
        mm = BinomialBayesMixedGLM.from_formula(clean_formula(rs, form), vc, rs).fit_vb()
        fe = pd.DataFrame({"term": mm.model.exog_names, "post_mean": mm.fe_mean, "post_sd": mm.fe_sd})
        fe["odds_ratio"] = np.exp(fe["post_mean"])
        fe["ci_low"] = np.exp(fe["post_mean"] - 1.96 * fe["post_sd"])
        fe["ci_high"] = np.exp(fe["post_mean"] + 1.96 * fe["post_sd"])
        fe.insert(0, "model", "Mixed logit, random intercepts builder + benchmark (VB)")
        allres = pd.concat([allres, fe[["model", "term", "odds_ratio", "ci_low", "ci_high"]]])
    except Exception as e:  # noqa: BLE001
        rep.p(f"_Mixed model skipped: {e}_")
    save_csv(allres, out, "rq2_rq4b_models_table_IX.csv", syn)

    key = allres[allres["term"].isin(["same_region", "same_country", "same_subregion", "self_built"])]
    rep.p("Table S4c - key estimates (odds ratios):")
    rep.table(key)

    obs, p = permutation_home_bias(rs, n_perm)
    rep.p(f"- Builder-level permutation test ({n_perm} permutations of builder regions): mean excess "
          f"home-region share = {100 * obs:.1f} percentage points, one-sided p = {p:.4f} (smallest possible {1 / (n_perm + 1):.4f}).")

    sb = rs.groupby("builder_id").apply(lambda z: pd.Series({
        "self_built_share_reported_pct": 100 * z.loc[z["reported"] == 1, "self_built"].mean(),
        "self_built_share_pool_pct": 100 * z["self_built"].mean()})).reset_index()
    sb["ratio_obs_to_pool"] = sb["self_built_share_reported_pct"] / sb["self_built_share_pool_pct"].replace(0, np.nan)
    save_csv(sb, out, "rq4b_self_built_by_builder.csv", syn)
    rep.p("RQ4b - self-built benchmarks, reported vs available (by builder):")
    rep.table(sb, 1)

    fig, ax = plt.subplots(figsize=(6.5, 4.5))
    im = ax.imshow(mat.values, cmap="Blues", vmin=0, vmax=100)
    ax.set_xticks(range(len(mat.columns)), mat.columns, rotation=30, ha="right")
    ax.set_yticks(range(len(mat.index)), mat.index)
    for i in range(mat.shape[0]):
        for j in range(mat.shape[1]):
            ax.text(j, i, f"{mat.values[i, j]:.0f}", ha="center", va="center", fontsize=9,
                    color="white" if mat.values[i, j] > 55 else "black")
    ax.set_xlabel("Origin region of the benchmark")
    ax.set_ylabel("HQ region of the model builder")
    ax.set_title("Who reports whose yardstick (% of each builder region's reports)")
    fig.colorbar(im, ax=ax, fraction=0.04)
    fig.tight_layout()
    stamp(fig, syn)
    fig.savefig(os.path.join(out, "figures", "fig_rq2_who_uses_whose_yardstick.png"), dpi=200)
    plt.close(fig)
    return rs


# --------------------------------------------------------------------------
# RQ3: life cycle (saturation, retirement)
# --------------------------------------------------------------------------
def score_panel(d):
    """All known scores per benchmark over time: independent and self-reported."""
    ind = d["independent_scores"].copy()
    if "builder_id" not in ind.columns:
        ind["builder_id"] = np.nan
    known = d["releases"].drop_duplicates("model_name").set_index("model_name")["builder_id"]
    ind["builder_id"] = ind["builder_id"].fillna(ind["model_name"].map(known))
    ind = ind[["model_name", "builder_id", "benchmark_id", "eval_date", "score", "se"]].rename(
        columns={"eval_date": "date"})
    ind["kind"] = "independent"
    rr = d["release_reports"].merge(d["releases"][["release_id", "model_name", "release_date", "builder_id"]],
                                    on="release_id", how="left")
    sr = rr[["model_name", "benchmark_id", "release_date", "self_score", "self_se", "builder_id"]].rename(
        columns={"release_date": "date", "self_score": "score", "self_se": "se"})
    sr["kind"] = "self"
    return pd.concat([ind, sr], ignore_index=True).dropna(subset=["date", "score"])


def saturation_dates(d, rule):
    b = d["benchmarks"].set_index("benchmark_id")
    panel = score_panel(d)
    out = {}
    for k, g in panel.groupby("benchmark_id"):
        if k not in b.index:
            continue
        if pd.notna(b.at[k, "saturation_date"]):
            out[k] = b.at[k, "saturation_date"]
            continue
        g = g.sort_values("date")
        ceiling = b.at[k, "score_ceiling"]
        hit = None
        for t in pd.to_datetime(g["date"].unique()):
            upto = g[g["date"] <= t]
            ok_ceiling = upto["score"].max() >= SAT_FRAC * ceiling
            recent = upto[upto["date"] > t - pd.Timedelta(days=SPREAD_WINDOW_DAYS)]
            top = recent.groupby("model_name")["score"].max().nlargest(SPREAD_TOPK)
            se = recent["se"].fillna(DEFAULT_SE).median()
            ok_spread = len(top) >= SPREAD_TOPK and (top.max() - top.min()) <= 2 * se
            if (rule == "ceiling" and ok_ceiling) or (rule == "spread" and ok_spread) or \
               (rule == "either" and (ok_ceiling or ok_spread)):
                hit = pd.Timestamp(t)
                break
        out[k] = hit
    return out


def rq3(d, rep, out, syn, sat_rule, study_end):
    from lifelines import AalenJohansenFitter, CoxPHFitter, KaplanMeierFitter
    from lifelines.statistics import logrank_test, multivariate_logrank_test
    rep.h("RQ3 - Life cycle: time to saturation and to retirement")
    b = d["benchmarks"].copy()
    panel = score_panel(d)
    sat = saturation_dates(d, sat_rule)
    last_use = panel.groupby("benchmark_id")["date"].max()
    b["sat_date"] = b["benchmark_id"].map(sat)
    b["last_use"] = b["benchmark_id"].map(last_use)
    b["retired"] = ((study_end - b["last_use"]).dt.days >= RETIRE_DAYS) | b["retired_date"].notna()
    b["retire_date"] = b["retired_date"].fillna(b["last_use"].where(b["retired"]))
    b = b.dropna(subset=["release_date"])

    def years(x):
        return (x - b["release_date"]).dt.days / 365.25

    b["T_sat"] = np.where(b["sat_date"].notna(), years(b["sat_date"]), years(pd.Series(study_end, index=b.index)))
    b["E_sat"] = b["sat_date"].notna().astype(int)
    first = np.fmin(years(b["sat_date"]).fillna(np.inf), years(b["retire_date"]).fillna(np.inf))
    b["T_any"] = np.where(np.isfinite(first), first, years(pd.Series(study_end, index=b.index)))
    b["E_cause"] = np.select(
        [b["sat_date"].notna() & (years(b["sat_date"]) <= years(b["retire_date"]).fillna(np.inf)),
         b["retire_date"].notna()], [1, 2], 0)
    b = b[b["T_sat"] > 0]
    save_csv(b[["benchmark_id", "name", "release_date", "sat_date", "last_use", "retired", "T_sat", "E_sat",
                "T_any", "E_cause"]], out, "rq3_benchmark_lifetimes.csv", syn)

    kmf = KaplanMeierFitter().fit(b["T_sat"], b["E_sat"])
    med = kmf.median_survival_time_
    n_sat = int(b["E_sat"].sum())
    rep.p(f"Saturation rule: '{sat_rule}' (ceiling fraction {SAT_FRAC}, top-{SPREAD_TOPK} spread within 2 SE). "
          f"Benchmarks: {len(b)}; saturated: {n_sat} ({100 * n_sat / len(b):.1f}%); "
          f"retired (>= {RETIRE_DAYS} days unused or coded): {int(b['retired'].sum())}.")
    rep.p(f"- Kaplan-Meier median time to saturation: {med:.2f} years" if np.isfinite(med)
          else "- Median time to saturation not reached (fewer than half saturated).")
    for t in [1, 2, 3]:
        rep.p(f"- Share saturated within {t} year(s): {100 * (1 - kmf.predict(t)):.1f}%")

    groups = {"expert_curated": "Expert-curated", "public_test_set": "Public test set",
              "is_agentic": "Agentic"}
    lr_rows = []
    fig, axes = plt.subplots(1, 3, figsize=(14, 4))
    for ax, (col, lab) in zip(axes, groups.items()):
        for v, cname in [(1, "yes"), (0, "no")]:
            s = b[b[col] == v]
            if len(s) > 1:
                KaplanMeierFitter().fit(s["T_sat"], s["E_sat"], label=f"{lab}: {cname} (n={len(s)})").plot_survival_function(ax=ax, ci_show=True)
        g1, g0 = b[b[col] == 1], b[b[col] == 0]
        if len(g1) > 1 and len(g0) > 1:
            t = logrank_test(g1["T_sat"], g0["T_sat"], g1["E_sat"], g0["E_sat"])
            lr_rows.append([lab, len(g1), len(g0), t.test_statistic, t.p_value])
        ax.set_xlabel("Years since release")
        ax.set_ylabel("Share not yet saturated")
        ax.set_title(lab)
    fig.tight_layout()
    stamp(fig, syn)
    fig.savefig(os.path.join(out, "figures", "fig_rq3_km_saturation.png"), dpi=200)
    plt.close(fig)

    if b["lead_m49_region"].nunique() > 1:
        t = multivariate_logrank_test(b["T_sat"], b["lead_m49_region"].fillna("not coded"), b["E_sat"])
        lr_rows.append(["Origin region (all)", len(b), np.nan, t.test_statistic, t.p_value])
    lr = pd.DataFrame(lr_rows, columns=["comparison", "n_yes", "n_no", "chi2", "p_value"])
    save_csv(lr, out, "rq3_logrank.csv", syn)
    rep.p("Log-rank tests:")
    rep.table(lr)

    x = b[["T_sat", "E_sat", "expert_curated", "public_test_set", "is_agentic"]].copy()
    x["native_construction"] = b["construction"].str.lower().eq("native").astype(int)
    x["industry_lead"] = b["lead_org_sector"].str.lower().eq("industry").astype(int)
    for rgn in sorted(b["lead_m49_region"].dropna().unique()):
        if rgn != REFERENCE_REGION and (b["lead_m49_region"] == rgn).sum() >= 5:
            x[f"region_{rgn}"] = (b["lead_m49_region"] == rgn).astype(int)
    x = x.loc[:, (x.nunique() > 1) | x.columns.isin(["T_sat", "E_sat"])]
    try:
        cph = CoxPHFitter(penalizer=0.01).fit(x, "T_sat", "E_sat")
        cs = cph.summary.reset_index()[["covariate", "exp(coef)", "exp(coef) lower 95%",
                                        "exp(coef) upper 95%", "p"]]
        cs.columns = ["covariate", "hazard_ratio", "ci_low", "ci_high", "p_value"]
        save_csv(cs, out, "rq3_cox.csv", syn)
        rep.p(f"Cox model for saturation (HR > 1 = saturates sooner; reference region: {REFERENCE_REGION}; "
              f"concordance {cph.concordance_index_:.2f}):")
        rep.table(cs)
        try:
            import contextlib
            import io
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                ph = cph.check_assumptions(x, p_value_threshold=0.05, show_plots=False)
            with open(os.path.join(out, "tables", "rq3_ph_check.txt"), "w") as f:
                f.write(buf.getvalue())
            rep.p("- Proportional-hazards check: " + ("violations flagged, see tables/rq3_ph_check.txt"
                  if ph else "no violations at p < 0.05") + ".")
        except Exception:  # noqa: BLE001
            pass
    except Exception as e:  # noqa: BLE001
        rep.p(f"_Cox model failed: {e}_")

    try:
        fig, ax = plt.subplots(figsize=(6, 4))
        for cause, lab, colr in [(1, "Saturated first", COLORS[0]), (2, "Retired before saturating", COLORS[1])]:
            ajf = AalenJohansenFitter(calculate_variance=False, seed=1)
            ajf.fit(b["T_any"], b["E_cause"], event_of_interest=cause)
            ajf.cumulative_density_.plot(ax=ax, color=colr, legend=False)
            ax.lines[-1].set_label(lab)
            val = ajf.cumulative_density_[ajf.cumulative_density_.index <= 2].iloc[-1, 0]
            rep.p(f"- Cumulative incidence at 2 years, {lab.lower()}: {100 * val:.1f}% (Aalen-Johansen).")
        ax.set_xlabel("Years since release")
        ax.set_ylabel("Cumulative incidence")
        ax.legend(frameon=False)
        ax.set_title("Competing risks: saturation vs retirement")
        fig.tight_layout()
        stamp(fig, syn)
        fig.savefig(os.path.join(out, "figures", "fig_rq3_competing_risks.png"), dpi=200)
        plt.close(fig)
    except Exception as e:  # noqa: BLE001
        rep.p(f"_Competing-risks curve failed: {e}_")
    return b


# --------------------------------------------------------------------------
# RQ4a: do builders drop a benchmark after falling behind?
# --------------------------------------------------------------------------
def rq4a(d, rep, out, syn, sat):
    rep.h("RQ4a - Dropping a benchmark after falling behind (discrete-time hazard)")
    r = d["releases"].sort_values("release_date")
    rr = d["release_reports"]
    panel = score_panel(d)
    rows = []
    for bid, rel in r.groupby("builder_id"):
        rel = rel.sort_values("release_date").reset_index(drop=True)
        reps = rr[rr["release_id"].isin(rel["release_id"])]
        for k in reps["benchmark_id"].unique():
            reported = [int(((reps["release_id"] == rid) & (reps["benchmark_id"] == k)).any())
                        for rid in rel["release_id"]]
            if 1 not in reported:
                continue
            start = reported.index(1)
            for i in range(start + 1, len(rel)):
                if reported[i - 1] == 0:
                    break
                prev_t = rel.loc[i - 1, "release_date"]
                own = reps[(reps["release_id"] == rel.loc[i - 1, "release_id"]) & (reps["benchmark_id"] == k)]["self_score"].max()
                others = panel[(panel["benchmark_id"] == k) & (panel["date"] <= prev_t) &
                               (panel["builder_id"].fillna("") != bid)]["score"].max()
                gap = (others - own) if pd.notna(own) and pd.notna(others) else np.nan
                saturated = int(pd.notna(sat.get(k)) and sat.get(k) <= prev_t)
                rows.append((bid, k, rel.loc[i, "release_id"], int(reported[i] == 0),
                             int(pd.notna(gap) and gap > BEHIND_MARGIN), gap, saturated, i - start))
                if reported[i] == 0:
                    break
    p = pd.DataFrame(rows, columns=["builder_id", "benchmark_id", "release_id", "dropped", "behind_prev",
                                    "gap_to_frontier", "saturated_prev", "spell_index"])
    save_csv(p, out, "rq4a_hazard_panel.csv", syn)
    if len(p) < 20 or p["dropped"].nunique() < 2:
        rep.p("_Too few spells for RQ4a._")
        return
    rep.p(f"Panel: {len(p)} builder x benchmark x release spells; drops: {int(p['dropped'].sum())}; "
          f"spells where the builder was behind (> {BEHIND_MARGIN} points): {int(p['behind_prev'].sum())}.")
    tab = p.groupby("behind_prev")["dropped"].agg(["sum", "count"]).reset_index()
    tab["drop_rate_pct"] = 100 * tab["sum"] / tab["count"]
    rep.table(tab, 1)
    res = gee_logit(p, "dropped ~ behind_prev + saturated_prev + spell_index", "builder_id",
                    "RQ4a GEE (builder clusters)")
    save_csv(res, out, "rq4a_model.csv", syn)
    rep.table(res[res["term"] != "Intercept"])


# --------------------------------------------------------------------------
# RQ4c: self-reported vs independent scores
# --------------------------------------------------------------------------
def dersimonian_laird(y, v):
    w = 1 / v
    mu_fe = (w * y).sum() / w.sum()
    q = (w * (y - mu_fe) ** 2).sum()
    df = len(y) - 1
    c = w.sum() - (w ** 2).sum() / w.sum()
    tau2 = max(0.0, (q - df) / c) if c > 0 else 0.0
    wr = 1 / (v + tau2)
    mu = (wr * y).sum() / wr.sum()
    se = np.sqrt(1 / wr.sum())
    i2 = max(0.0, (q - df) / q) * 100 if q > 0 else 0.0
    return mu, se, tau2, i2, q


def rq4c(d, rep, out, syn):
    rep.h("RQ4c - Self-reported vs independent scores")
    rr = d["release_reports"].merge(d["releases"][["release_id", "model_name", "builder_id", "b_m49_region",
                                                    "release_date"]], on="release_id", how="left")
    rr = rr.dropna(subset=["self_score"])
    ind = d["independent_scores"].dropna(subset=["score"])
    m = rr.merge(ind, on=["model_name", "benchmark_id"], how="inner", suffixes=("", "_ind"))
    if len(m) == 0:
        rep.p("_No model x benchmark pairs with both a self-reported and an independent score._")
        return
    m["gapdays"] = (m["eval_date"] - m["release_date"]).abs().dt.days
    m = m.sort_values("gapdays").drop_duplicates(["release_id", "benchmark_id"])
    m["diff"] = m["self_score"] - m["score"]
    m["var"] = m["self_se"].fillna(DEFAULT_SE) ** 2 + m["se"].fillna(DEFAULT_SE) ** 2
    m["z"] = m["diff"] / np.sqrt(m["var"])
    m["discrepant"] = (m["z"].abs() > 1.96).astype(int)
    save_csv(m[["release_id", "model_name", "builder_id", "b_m49_region", "benchmark_id", "self_score",
                "score", "source", "diff", "z", "discrepant"]], out, "rq4c_matched_pairs.csv", syn)

    md, sd = m["diff"].mean(), m["diff"].std(ddof=1)
    mu, se, tau2, i2, q = dersimonian_laird(m["diff"].values, m["var"].values)
    disc = m[m["discrepant"] == 1]
    up = int((disc["diff"] > 0).sum())
    bt = stats.binomtest(up, len(disc), 0.5) if len(disc) else None
    rep.p(f"Matched pairs: {len(m)} ({m['model_name'].nunique()} models, {m['benchmark_id'].nunique()} benchmarks, "
          f"{m['builder_id'].nunique()} builders).")
    rep.p(f"- Bland-Altman: mean difference (self - independent) = {md:.2f} points; "
          f"95% limits of agreement {md - 1.96 * sd:.2f} to {md + 1.96 * sd:.2f}.")
    rep.p(f"- Random-effects pooled difference = {mu:.2f} points (95% CI {mu - 1.96 * se:.2f} to {mu + 1.96 * se:.2f}); "
          f"tau^2 = {tau2:.2f}; I^2 = {i2:.0f}%.")
    if bt is not None:
        rep.p(f"- Discrepant pairs (|z| > 1.96): {len(disc)} of {len(m)} ({100 * len(disc) / len(m):.1f}%); "
              f"of these, {up} favour the builder (binomial p = {bt.pvalue:.3f}).")

    sub = []
    for g, x in m.groupby(m["b_m49_region"].fillna("not coded")):
        if len(x) >= 3:
            mu_g, se_g, _, i2_g, _ = dersimonian_laird(x["diff"].values, x["var"].values)
            sub.append([g, len(x), mu_g, mu_g - 1.96 * se_g, mu_g + 1.96 * se_g, i2_g,
                        100 * x["discrepant"].mean()])
    sub = pd.DataFrame(sub, columns=["builder_region", "pairs", "pooled_diff", "ci_low", "ci_high", "I2_pct",
                                     "discrepant_pct"])
    save_csv(sub, out, "rq4c_by_builder_region.csv", syn)
    rep.p("By builder HQ region:")
    rep.table(sub, 2)

    fig, ax = plt.subplots(figsize=(6, 4))
    avg = (m["self_score"] + m["score"]) / 2
    ax.scatter(avg, m["diff"], s=14, alpha=0.6, color=COLORS[0])
    for yv, ls in [(md, "-"), (md - 1.96 * sd, "--"), (md + 1.96 * sd, "--")]:
        ax.axhline(yv, color="gray", ls=ls, lw=1)
    ax.axhline(0, color="black", lw=0.6)
    ax.set_xlabel("Mean of self-reported and independent score")
    ax.set_ylabel("Self-reported minus independent (points)")
    ax.set_title("Bland-Altman: self-reported vs independent")
    fig.tight_layout()
    stamp(fig, syn)
    fig.savefig(os.path.join(out, "figures", "fig_rq4c_bland_altman.png"), dpi=200)
    plt.close(fig)


# --------------------------------------------------------------------------
# RQ5: agentic reporting and quality
# --------------------------------------------------------------------------
def rq5(d, rep, out, syn):
    rep.h("RQ5 - Agentic benchmarks: reporting completeness and quality")
    b = d["benchmarks"]
    ag = set(b.loc[b["is_agentic"] == 1, "benchmark_id"])
    rr = d["release_reports"].merge(d["releases"][["release_id", "builder_id", "b_m49_region", "release_date"]],
                                    on="release_id", how="left")
    x = rr[rr["benchmark_id"].isin(ag)].copy()
    fields = ["scaffold_reported", "attempts_reported", "cost_reported", "ci_reported"]
    rows = []
    for f in fields:
        v = x[f].dropna()
        v = v[v.astype(str).str.strip() != ""]
        k, n = int(to_bool(v).sum()), len(v)
        p, lo, hi = wilson(k, n)
        rows.append([f.replace("_", " "), k, n, 100 * p, 100 * lo, 100 * hi])
    t = pd.DataFrame(rows, columns=["item", "yes", "n", "pct", "ci_low", "ci_high"])
    save_csv(t, out, "rq5_reporting_completeness.csv", syn)
    rep.p(f"Agentic benchmark reports by builders: {len(x)} (from {x['release_id'].nunique()} releases).")
    rep.table(t, 1)
    if len(x):
        x["all_four"] = sum(to_bool(x[f].fillna("0")) for f in fields).eq(4).astype(int)
        byr = x.groupby(x["b_m49_region"].fillna("not coded"))["all_four"].agg(["sum", "count"]).reset_index()
        byr["pct_all_four"] = 100 * byr["sum"] / byr["count"]
        save_csv(byr, out, "rq5_all_four_by_region.csv", syn)
        rep.p("Reports with all four items (scaffold, attempts, cost, CI), by builder region:")
        rep.table(byr, 1)

    aud = d.get("agentic_audit")
    if aud is not None and len(aud):
        aud = aud.copy()
        for c in ["abc_task_validity", "abc_outcome_validity", "abc_reporting"]:
            aud[c] = to_num(aud[c])
        aud = aud.merge(b[["benchmark_id", "lead_m49_region", "lead_org_sector"]], on="benchmark_id", how="left")
        desc = aud[["abc_task_validity", "abc_outcome_validity", "abc_reporting"]].describe().T.reset_index()
        save_csv(desc, out, "rq5_abc_scores.csv", syn)
        rep.p(f"ABC audit of {len(aud)} agentic benchmarks (component scores, 0-1):")
        rep.table(desc[["index", "count", "mean", "std", "min", "50%", "max"]], 2)
        flawed = (aud["abc_outcome_validity"] < 1).sum()
        rep.p(f"- Benchmarks failing at least one outcome-validity item: {flawed} of {len(aud)} "
              f"({100 * flawed / len(aud):.1f}%).")
    else:
        rep.p("_agentic_audit.csv not supplied: ABC audit skipped._")


# --------------------------------------------------------------------------
def main():
    global SAT_FRAC, RETIRE_DAYS
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data-dir", required=True)
    ap.add_argument("--out", default="results")
    ap.add_argument("--rq", default="all", help="all, or a comma list of: prisma,1,2,3,4a,4c,5")
    ap.add_argument("--perm", type=int, default=2000, help="permutations for the home-bias test")
    ap.add_argument("--sat-rule", default="either", choices=["ceiling", "spread", "either"])
    ap.add_argument("--sat-frac", type=float, default=SAT_FRAC)
    ap.add_argument("--retire-days", type=int, default=RETIRE_DAYS)
    ap.add_argument("--study-end", default="2026-12-31", help="end of the observation window")
    ap.add_argument("--static-pool", action="store_true",
                    help="RQ2: candidate pool = all benchmarks other builders reported (use when release dates are missing)")
    args = ap.parse_args()
    SAT_FRAC, RETIRE_DAYS = args.sat_frac, args.retire_days

    os.makedirs(os.path.join(args.out, "tables"), exist_ok=True)
    os.makedirs(os.path.join(args.out, "figures"), exist_ok=True)
    syn = os.path.exists(os.path.join(args.data_dir, "SYNTHETIC.txt"))
    rep = Report(args.out, syn)
    which = set(args.rq.split(",")) if args.rq != "all" else {"prisma", "1", "2", "3", "4a", "4c", "5"}

    d = load_all(args.data_dir)
    study_end = pd.Timestamp(args.study_end)
    rep.p(f"Data: {args.data_dir}; observation window ends {study_end.date()}.")

    if "prisma" in which:
        prisma_and_reliability(d, rep, args.out, syn)
    if "1" in which:
        rq1(d, rep, args.out, syn)
    if "2" in which:
        rq2_rq4b(d, rep, args.out, syn, args.perm, args.static_pool)
    sat = {}
    if "3" in which or "4a" in which:
        if "3" in which:
            rq3(d, rep, args.out, syn, args.sat_rule, study_end)
        sat = saturation_dates(d, args.sat_rule)
    if "4a" in which:
        rq4a(d, rep, args.out, syn, sat)
    if "4c" in which:
        rq4c(d, rep, args.out, syn)
    if "5" in which:
        rq5(d, rep, args.out, syn)

    rep.save()
    with open(os.path.join(args.out, "run_settings.json"), "w") as f:
        json.dump({**vars(args), "SAT_FRAC": SAT_FRAC, "RETIRE_DAYS": RETIRE_DAYS,
                   "ACTIVE_POOL_DAYS": ACTIVE_POOL_DAYS, "BEHIND_MARGIN": BEHIND_MARGIN,
                   "DEFAULT_SE": DEFAULT_SE, "synthetic": syn}, f, indent=2)
    print(f"Done. See {os.path.join(args.out, 'RESULTS.md')}")


if __name__ == "__main__":
    main()
