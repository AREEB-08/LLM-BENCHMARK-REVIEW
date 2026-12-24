# Who Builds the Yardstick?

**A systematic review of the landscape, geography, adoption, life cycle and selective reporting of LLM and agent
benchmarks (2020–2026).**

Benchmarks decide which large language models are called state of the art. This review follows a benchmark from
the lab that builds it, to the companies that report it, to the point where it stops being informative. It is a
PRISMA 2020 review and meta-analysis of benchmarks from arXiv, OpenReview, the ACL Anthology, IEEE Xplore, Scopus,
Semantic Scholar and the grey literature of model builders. Reported scores are matched to independent
evaluations.

> **Status (24 December 2026).** Protocol and pilot stage. The manuscript is complete at 15 pages before the
> references. The 20 values marked `[TBD]` are filled once coding is finished. The analysis code has only been
> tested on synthetic data, so nothing in this repository is a finding yet.

## Research questions

| RQ | Topic | Question |
|---|---|---|
| RQ0 | Landscape | What do benchmarks measure, and how has this changed from 2020 to 2026? Covers capability, task format, LLM-judge scoring, language, static or live design, size, openness and contamination defences. |
| RQ1 | Geography and sector | Who creates benchmarks, by region, country, sector and institution? |
| RQ2 | Adoption | Do quality, region or sector predict which benchmarks builders report? Do builders favour benchmarks from their own region (home bias)? |
| RQ3 | Life cycle and succession | How long does a benchmark take to reach first adoption, saturation and retirement, and what replaces it? |
| RQ4 | Selective reporting | Do builders drop benchmarks after falling behind? Do they over-report benchmarks they built, or report scores that differ from independent ones? |
| RQ5 | Agentic benchmarks | How completely do agentic results report scaffold, attempts and cost? How do agentic benchmarks score on the Agentic Benchmark Checklist? |

## What is in this repository

| Path | What it is |
|---|---|
| [`Who Builds the Yardstick Systematic Review of LLM and Agent Benchmarks.docx`](Who%20Builds%20the%20Yardstick%20Systematic%20Review%20of%20LLM%20and%20Agent%20Benchmarks.docx) | **The manuscript.** Sections I–XI, Tables I–X, Figures 1–4 and 87 references. The text before the references fills 15 pages; 21 pages in total. |
| [`Who Builds the Yardstick - Supplementary Material.docx`](Who%20Builds%20the%20Yardstick%20-%20Supplementary%20Material.docx) | S1 search strings for each source, S2 coding rules, S3 pilot script description, and S4 result shells (Tables S4a–S4c plus the five planned result figures). |
| [`comparison/`](comparison) | The comparison notebook, plus the data behind every table and figure (see below). |
| [`main_analysis/`](main_analysis/main_analysis) | Analysis code for RQ1–RQ5, PRISMA and coder reliability. Also holds blank coding templates and a synthetic test set. |
| `LLM benchmark review - related papers scored.xlsx` | The related-paper pool: 220 papers and sources, with relevance score, category, RQs, access, download status and local file. |
| `Related papers scored - LLM benchmark review.pdf` | Older PDF export of the pool (11 Dec 2026, 132 papers). The spreadsheet is the current version. |
| [`papers/`](papers) | Local copies of the papers and web sources, plus the download logs (see below). |
| [`_backup/`](_backup) | Earlier versions of the manuscript (before the RQ0 edits; before the 15-page cut) and of the spreadsheet. |
| [`what_to_do_next.md`](what_to_do_next.md) | Plain-language guide: the idea and hypotheses, progress so far, next steps and project structure. Its figures and their script are in `docs/what_to_do_next/`. |

### `comparison/`: the data behind the paper

Every table and figure in the manuscript is built from a file here. To change one, edit the file, re-run the
notebook and then update the Word document. The notebook reports anything in the Word file that no longer
matches.

| In the paper | Built from |
|---|---|
| Table I (coverage of prior surveys) and Fig. 2 | `data/table01_prior_studies.csv` |
| Table II (sources) | `data/table02_sources.csv` |
| Table III (eligibility) | `data/table03_eligibility.csv` |
| Table IV (coding fields) | `data/table04_codebook.csv` |
| Table V (analysis plan) | `data/table05_analysis_plan.csv` |
| Table VI (prior quantitative evidence) | `data/table06_prior_evidence.csv` |
| Table VII (case studies) | `data/table07_case_studies.csv` |
| Table VIII (pilot) | `data/table08_pilot.csv` |
| Table IX (interpretation) | `data/table09_interpretation.csv` |
| Table X (threats to validity) | `data/table10_threats.csv` |
| Fig. 1 (RQs and life cycle) | drawn in the notebook |
| Fig. 3 (PRISMA flow) | `data/fig3_prisma_counts.csv` |
| Fig. 4 (benchmark lineages) | `data/fig4_lineage_nodes.csv`, `fig4_lineage_edges.csv`, `fig4_events.csv` |
| Tables S4a–S4c (supplement) | `data/s4a_…`, `s4b_…`, `s4c_…_shell.csv` |
| Every number taken from prior work | `data/claims_register.csv`: 51 claims, each with its source and local file |

The outputs are in `figures/` (PNG, 300 dpi) and `tables/`. `tables/all_tables.xlsx` holds every table, and the
check results are in `check_summary.csv`, `claims_check.csv` and `removed_numbers.csv`. `figS1_coverage_matrix.png`
is an extra heat map that appears only in the notebook.

### `papers/`: sources

| Folder | Contents |
|---|---|
| `papers/pool/` | 115 files: papers from the scored pool |
| `papers/new/` | 66 files: papers added while revising |
| `papers/grey/` | 45 files: grey literature (company posts, leaderboards, news), saved as PDF, HTML or JSON; some are Internet Archive copies |
| `papers/_logs/` | Download logs (`arxiv_log.csv`, `oa_log.csv`, `grey_log.csv`), `case_study_fact_sheet.md` (dated sources for the five case studies) and `NEEDS_BROWSER.md` (papers still to get) |

In the spreadsheet, 204 rows are *Downloaded*, 14 are *To get* (listed with links in `NEEDS_BROWSER.md`) and 2 are
*Not needed*. Every *Downloaded* row names its file in the **Local file** column.

The files in `papers/` are copies of third-party works collected for screening and fact-checking. Copyright stays
with their authors and publishers, and many of them do not allow redistribution.

## The comparison notebook

`comparison/comparison.ipynb` rebuilds every table and figure and checks the manuscript against them. It is the
check to run after any change to the paper.

**Requirements:** Python 3 with `pandas`, `numpy`, `matplotlib`, `Pillow`, `openpyxl` and `pymupdf` (or `pypdf`).
The page-count check also needs Microsoft Word on Windows and `pywin32`; without them that check is skipped.

**Run it** from the `comparison` folder, in Jupyter or VS Code, with *Restart & Run All*. It reads `data/`, the
downloaded sources in `papers/` and the two Word files, and writes `figures/` and `tables/`.

**What it checks:**

| Section | Checks |
|---|---|
| A. Prior reviews | Table I and Fig. 2: no prior study covers more than 5.5 of the 9 dimensions; this review covers all 9 |
| B. Claims against sources | Every number taken from prior work is searched for in the downloaded source. FrontierMath o3 is recomputed from Epoch AI's raw data. |
| C. Tables | Rebuilds Tables II–X and the supplement shells; writes `all_tables.xlsx` |
| D. Figures | Rebuilds Figs 1, 3 and 4. Checks release months against arXiv IDs and event dates against Table VII. |
| E. Manuscript | Checks the Word file: (E1) every table cell; (E2) every figure, pixel by pixel; (E3) numbering and cross-references; (E4) citations against references; (E5) that every registered claim appears; (E6) the 15-page limit; (E7) what changed since the previous version; (E8) the `[TBD]` placeholders left |

**Latest run (24 Dec 2026):** 21 pass, 1 warning, 2 for information, 0 failures. The warning: three claims have no
local primary copy to check against (Tiwari et al. 2026; OpenAI's 25.2% for o3; TechCrunch 2025).

## Analysis code

[`main_analysis/main_analysis/`](main_analysis/main_analysis) turns the coded data into the results for RQ1–RQ5
(Section VII and Supplementary S4), the PRISMA counts and coder reliability. Its README covers the coding sheets,
the options and the decisions to preregister.

```bash
pip install "pandas<3" numpy scipy statsmodels lifelines matplotlib
cd main_analysis/main_analysis
python main_analysis.py --data-dir synthetic_data --out test_results   # test run on synthetic data
```

Use pandas 2.x, because statsmodels 0.14 fails to import with pandas 3. `lifelines` is needed for RQ3. In the
synthetic test the code recovers the effects built into the data. `synthetic_results/` holds that run, stamped
*SYNTHETIC DATA – NOT RESULTS*.

## Open items

For a plain-language explanation of the project, a progress report and the step-by-step plan, see
[`what_to_do_next.md`](what_to_do_next.md).

- **Fill the 20 `[TBD]` values** once coding is complete. The 15-page budget is full, so new text needs matching
  cuts. Re-run the notebook after each change: check E6 shows the page count.
- **Register the protocol on OSF** and add the registration ID (one of the `[TBD]` values).
- **Fetch the 14 remaining papers** listed in `papers/_logs/NEEDS_BROWSER.md`. Most need a browser or university
  access.
- **Extend the analysis code** to what the paper plans but the code does not yet cover:
  - RQ0 landscape trends (Table S4a and the RQ0 rows of Table S4c), with the matching fields in the coding templates
  - the RQ3 succession network
  - the regional activity index and the top-three-country share
  - the pilot script `pilot_home_bias.py` described in Supplementary S3
- **Choose a licence** for the code and data, which the paper says are released. There is no licence file yet.
