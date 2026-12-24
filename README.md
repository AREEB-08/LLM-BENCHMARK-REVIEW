# Who Builds the Yardstick?

A systematic review of the landscape, geography, adoption, life cycle and selective reporting of LLM and agent
benchmarks (2020–2026). The review is preregistered as a protocol with a pilot; values marked `[TBD]` are filled
once coding is complete.

## Contents

| Path | What it is |
|---|---|
| `Who Builds the Yardstick Systematic Review of LLM and Agent Benchmarks.docx` | The manuscript: 15 pages before the references, Tables I–X, Figures 1–4 |
| `Who Builds the Yardstick - Supplementary Material.docx` | S1 search strings, S2 coding rules, S3 pilot script, S4 result shells |
| `comparison/comparison.ipynb` | Rebuilds every table and figure and checks the manuscript against the data (see below) |
| `comparison/data/` | The data behind each table and figure, and `claims_register.csv`: every number taken from prior work, with its source |
| `comparison/figures/`, `comparison/tables/` | Figures at 300 dpi; all tables in `all_tables.xlsx`; check results |
| `main_analysis/` | Analysis code for RQ1–RQ5, coding templates, and a synthetic test set (not results) |
| `LLM benchmark review - related papers scored.xlsx` | The related-paper pool: scores, categories, status and the local file for each paper |
| `papers/` | Local copies of the papers and web sources (`pool/`, `new/`, `grey/`) and download logs (`_logs/`) |
| `_backup/` | Earlier versions of the manuscript and spreadsheet |

## The comparison notebook

Run `comparison/comparison.ipynb` from the `comparison` folder (Kernel → Restart & Run All). It needs `pandas`,
`matplotlib`, `pymupdf` (or `pypdf`) and `Pillow`. It:

1. compares this review with 14 prior reviews (Table I, Fig. 2);
2. checks every number taken from prior work against the downloaded source (`claims_register.csv`);
3. rebuilds Tables II–X, the supplementary shells and Figures 1, 3 and 4;
4. checks the Word manuscript: every table cell, every figure, numbering, cross-references, citations against
   references, registered claims, and the 15-page limit (the page count needs Microsoft Word on Windows);
5. lists what changed since the previous version and the placeholders left to fill.

To change a table or figure, edit its CSV in `comparison/data/`, re-run the notebook and update the Word file; the
checks show anything that no longer matches.

## Analysis code

See `main_analysis/main_analysis/README.md`. With pandas 3 the installed statsmodels 0.14.5 fails to import and
`lifelines` is needed for RQ3, so use an environment with pandas 2.x until statsmodels supports pandas 3.
