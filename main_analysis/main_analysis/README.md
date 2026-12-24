# Main analysis for "Who Builds the Yardstick?"

This folder turns your team's coded literature data into the tables, figures and numbers for
RQ1–RQ5 (Section VII and the result shells in Supplementary S4), plus the PRISMA counts and inter-coder
reliability. It needs no GPU and runs no models: a laptop finishes in under a minute.

**Not covered yet** (planned in the paper, Table V, but not coded here): the RQ0 landscape trends (Table S4a and
the RQ0 rows of Table S4c), the RQ3 succession network, the regional activity index and the top-three-country
share (the code reports the top-five share), and the pilot script `pilot_home_bias.py` described in
Supplementary S3. The coding templates also lack the RQ0 design fields listed in Table IV.

## Files

| File | What it does |
|---|---|
| `main_analysis.py` | The analysis for RQ1–RQ5, PRISMA and reliability. Writes `RESULTS.md`, `tables/`, `figures/`. |
| `templates/*.csv` | Blank coding sheets, one example row each (rows whose first cell starts with `EXAMPLE` are ignored). |
| `templates/countries.csv` | ISO3 → UN M49 region and sub-region for 77 countries. **Fill `wb_income`** from the current World Bank country-and-lending-groups file (it changes every 1 July). Add any missing country. |
| `from_benchmarking_cultures.py` | Converts the Benchmarking-Cultures-25 dataset (Baack et al., FAccT 2026) into these templates, so RQ1 and RQ2/RQ4b can run on real 2025 data now. |
| `make_templates_and_synthetic.py` | Rebuilds the templates and a synthetic test set with known effects. |
| `synthetic_data/`, `synthetic_results/` | The test data and what the code produced from it. **Not results.** Every output is stamped. |

## Quick start

```bash
pip install "pandas<3" numpy scipy statsmodels lifelines matplotlib   # statsmodels 0.14 fails to import with pandas 3
cp -r templates coded_data              # then fill coded_data/*.csv
python main_analysis.py --data-dir coded_data --out results
# open results/RESULTS.md: each section matches a part of Section VII
```

Run only some parts with `--rq prisma,1,2` (choices: `prisma,1,2,3,4a,4c,5`).

Real 2025 data today (after downloading the dataset from Hugging Face on a normal internet connection):

```bash
python from_benchmarking_cultures.py --bc25-dir bc25 --out bc25_coded
python main_analysis.py --data-dir bc25_coded --out bc25_results --rq 1,2 --static-pool
```

`--static-pool` is needed if the dataset has no model release dates; check `sponsor_builder_id` by hand, because
the self-built match there is a fuzzy name match.

## What to code (one CSV each)

| Sheet | One row per | Key fields |
|---|---|---|
| `benchmarks` | benchmark | `release_date`, `is_agentic`, `construction` (native/translated/mixed), `expert_curated`, `public_test_set`, `lead_org`, `lead_org_sector`, `lead_country_iso3` (country with most fractional author credit), `hq_country_iso3` (HQ of the lead organisation), `sponsor_builder_id` (builder that built or funded it; blank if none), `score_ceiling`, optional hand-coded `saturation_date` / `retired_date` |
| `benchmark_authors` | author × affiliation | `country_iso3` from OpenAlex/ROR, `sector` |
| `builders` | model builder | `hq_country_iso3`, `sector` |
| `releases` | model release | `builder_id`, `model_name`, `release_date` |
| `release_reports` | benchmark reported in a release | `self_score`, `self_se`; for agentic benchmarks `scaffold_reported`, `attempts_reported`, `cost_reported`, `ci_reported` (1/0) |
| `independent_scores` | third-party score | `model_name` (same spelling as in `releases`), `score`, `se`, `source` (Epoch AI, HELM, HAL, …) |
| `agentic_audit` | agentic benchmark | ABC checklist component scores (0–1) |
| `screening_log` | search record | `source_db`, `duplicate`, reviewer decisions `ta_r1/ta_r2/ta_final`, `ft_r1/ft_r2/ft_final`, `exclusion_code` (EC-1…EC-5) |
| `coding_reliability` | double-coded item × field | `coder1`, `coder2` |

Scores are in points on the benchmark's own scale (0–100 for accuracy). Dates are `YYYY-MM-DD`.

## What each output feeds in the paper

| Paper item | Output |
|---|---|
| Fig. 3 (PRISMA) | `tables/prisma_counts.csv`, exclusion reasons, kappa lines in `RESULTS.md` |
| Section IV, reliability | `tables/coding_reliability.csv` (Cohen's κ and Krippendorff's α per field) |
| RQ1, Table S4b and RQ1 rows of Table S4c | `rq1_regions_table_VIII.csv`, `rq1_countries.csv`, `rq1_income_groups.csv`, `rq1_sectors.csv`, `rq1_concentration.csv` (HHI, top-5 share, Gini), `fig_rq1_geography.png` |
| RQ2 + RQ4b, rows of Table S4c | `rq2_rq4b_models_table_IX.csv` (GEE with builder-clustered robust SEs; mixed logit with random intercepts for builder and benchmark), permutation test line, `fig_rq2_who_uses_whose_yardstick.png` |
| RQ3 | `rq3_benchmark_lifetimes.csv`, Kaplan–Meier, log-rank, Cox (`rq3_cox.csv`), Aalen–Johansen competing risks, `fig_rq3_*.png` |
| RQ4a | `rq4a_hazard_panel.csv`, `rq4a_model.csv` (discrete-time hazard of dropping a benchmark after being behind) |
| RQ4c | `rq4c_matched_pairs.csv`, Bland–Altman, DerSimonian–Laird pooled difference, `fig_rq4c_bland_altman.png` |
| RQ5 | `rq5_reporting_completeness.csv` (Wilson 95% CIs), `rq5_all_four_by_region.csv`, `rq5_abc_scores.csv` |

Two file names keep the table numbers of an earlier draft (`..._table_VIII.csv`, `..._table_IX.csv`); the labels inside
`RESULTS.md` use the current numbering.

## Decisions you must make before the real run

1. **Saturation rule.** The default (`--sat-rule either`) marks a benchmark saturated when the best score reaches
   95% of the ceiling **or** the top-5 recent models sit within 2 standard errors. The paper says saturation follows
   Akhtar et al. (ICML 2026); read their definition and either set `--sat-rule` / `--sat-frac` to match, or
   hand-code `saturation_date` with their index (their code: github.com/evaleval/benchmark-saturation).
   Hand-coded dates always win.
2. **Retirement** = 12 months with no report anywhere (`--retire-days 365`), observed up to `--study-end`.
3. **"Behind" margin** for RQ4a (`BEHIND_MARGIN = 1.0` points at the top of the script).
4. **Reference region** for the Cox model (`REFERENCE_REGION = "Americas"`).

Record these in the OSF preregistration before you look at the real results. `run_settings.json` saves what each run used.

## Check on synthetic data (code test, not findings)

The synthetic set has effects built in. The code recovered them:

| Injected | Recovered |
|---|---|
| Home-region bias, OR ≈ 2.0 | GEE OR 2.09 (1.68–2.60); mixed logit OR 2.16; permutation p < 0.001 |
| Self-built over-reporting, OR ≈ 3.3 | GEE OR 2.54 (1.08–5.97); mixed logit OR 3.70 |
| Self-reported − independent = +0.8 points | pooled +0.74 (0.63–0.86) |
| Strong "drop when behind" effect (separate test, full independent coverage) | OR 4.46 (2.75–7.22) |
| Null data (no effects, Benchmarking-Cultures-style) | OR 1.02, permutation p = 0.37 |

One honest limit shows up here: with the default synthetic set, where independent scores cover only some builders,
the milder "drop when behind" effect was **not** recovered (OR 0.99). "Behind" is measured with noise when
independent coverage is thin, so RQ4a needs Epoch/HELM/HAL scores for as many builder × benchmark pairs as you can
get, and the paper should report RQ4a as the least certain test.
