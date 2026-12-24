# What to do next

*Who Builds the Yardstick? A systematic review of LLM and agent benchmarks. Status on 25 December 2026.*

This note is for everyone on the project. It covers four things:

1. what the project is about, in plain words, with our hypotheses;
2. how much work is done;
3. what to do next, step by step;
4. how the project folder is organised.

> **In one minute**
> - **The idea.** AI models are judged by *benchmarks*, which are exams for AI. We follow these exams through their
>   whole life: who writes them, which companies use them, whether companies report results fairly, and when an
>   exam gets too easy and is replaced.
> - **Where we are.** The plan, the 15-page paper, the checking tools and the analysis code are ready. We have
>   **not collected the real data yet**, so we have no findings yet.
> - **Next.** Run the pilot on 2025 data and register the plan on OSF. Then search, screen and code the
>   benchmarks, run the analysis and fill in the 20 `[TBD]` values in the paper.

---

## Contents

1. [Our idea in simple words](#1-our-idea-in-simple-words)
2. [How much work is done](#2-how-much-work-is-done)
3. [What to do next](#3-what-to-do-next)
4. [Project structure](#4-project-structure)
5. [Rules to keep](#5-rules-to-keep)

---

## 1. Our idea in simple words

### Benchmarks are exams for AI

When a company such as OpenAI, Google or DeepSeek releases a new model, it publishes a report full of scores on
**benchmarks**: fixed sets of questions or tasks, like MMLU (school and university questions) or SWE-bench (fixing
real software bugs). The higher the score, the "better" the model. Benchmarks decide which model is called the
best, which research gets money, and even how governments judge risk.

So we should check the exams themselves. Think of the companies as students and the benchmarks as exams:

| In school | In AI |
|---|---|
| Who writes the exam? | Which lab, company and country builds the benchmark? |
| Which exam results does a student put on the report card? | Which benchmarks does a company show in its model report? |
| Does the student hide the exams they failed? | Does a company stop reporting a benchmark once it falls behind? |
| Does the student grade their own exam? | Does a company report its own benchmark, or a score that is higher than an independent re-test? |
| The exam gets too easy and everyone gets full marks | The benchmark is *saturated* and no longer separates good models from bad ones |
| A harder exam replaces it | A new benchmark *succeeds* the old one, as MMLU-Pro followed MMLU |

**The gap.** Earlier studies looked at one piece at a time: only how benchmarks are made, only one year of company
reports, or only saturation. **Nobody has followed a benchmark through its whole life in one dataset.** That is
what this review does.

### The life of a benchmark, and what we expect to find

The figure shows the five stages of a benchmark's life, the research question (RQ) for each stage, and the
**hypothesis** we test there. A hypothesis is what we expect to find; the data will either support it or not.

![The five stages of a benchmark's life, with the research question and hypothesis for each](docs/what_to_do_next/fig_a_idea_hypotheses.png)

*Figure A. The five stages of a benchmark's life. RQ0 covers every stage; RQ5 looks at AI agents at every stage.
The hypotheses H1–H7 come from Table V of the paper.*

### Our hypotheses in a table

| | Research question | We expect that… | How we will test it | What earlier studies found |
|---|---|---|---|---|
| — | **RQ0** What do benchmarks measure? | *No hypothesis.* We describe how formats change, for example more benchmarks scored by another AI ("LLM judge"), more "live" benchmarks with fresh questions, more agent tasks | Count each design feature by release year | 42.6% of 445 benchmarks reuse existing data (Bean et al., 2025) |
| **H1** | **RQ1** Who builds them? | A few countries write most benchmarks, **more concentrated than AI research in general** | Give each country its share of author credit, then measure how concentrated it is (Gini coefficient, top-three share) | Top three countries: 83% of benchmark outputs, Gini 0.89 (Cebrian et al., 2025) |
| **H2** | **RQ2** Which ones are used? | Companies prefer benchmarks from **their own region** (home bias) | For every benchmark, company and year: did the company report it? Compare own-region with other-region benchmarks (an odds ratio above 1 supports H2) | 63.2% of 231 benchmarks were used by only one company (Baack et al., 2026); home bias itself is still untested |
| **H3** | **RQ3** How long do they last? | Benchmarks written by **experts** take longer to become too easy | Time from release to saturation and to retirement, compared between expert-made and other benchmarks (survival analysis) | 29 of 60 popular benchmarks are highly saturated (Akhtar et al., 2026) |
| **H4** | **RQ4a** Selective reporting | A company that **falls behind** on a benchmark tends to **stop reporting** it | After a company scores below its rivals, is it more likely to drop that benchmark in its next release? | Meta tested 27 private model variants on Chatbot Arena before Llama 4 (Singh et al., 2025) |
| **H5** | **RQ4b** Own benchmarks | Companies over-report benchmarks **they built or paid for** | Compare how often companies report their own or sponsored benchmarks with all other benchmarks | 36 of 231 highlighted benchmarks were built by the company reporting them (Baack et al., 2026) |
| **H6** | **RQ4c** Honest scores | Companies' own scores **differ** from independent re-tests, in either direction | Match each self-reported score with an independent one (Epoch AI, HELM and others) and measure the average gap | Only 0.69% of model–benchmark pairs appear in more than one source (Psychias et al., 2026) |
| **H7** | **RQ5** AI agents | **Fewer than half** of agent results say what the run cost or how many attempts it took | Share of agent results that report cost, attempts and scaffold, with a quality checklist score | 7 of 10 agent benchmarks have flaws in how success is judged (Zhu et al., 2025) |

For each hypothesis, the paper also says what a positive and a null result would mean and who should act on it
(Table IX).

### Why this review is new

Each dot below is an earlier review: how many benchmarks it covered against how many of our 9 topics it covered.
None covers more than 5.5 of the 9 topics. This review covers all 9.

![Earlier reviews: benchmarks covered against topics covered](comparison/figures/fig2_prior_coverage.png)

*Figure 2 of the paper, made by the comparison notebook from `comparison/data/table01_prior_studies.csv`.*

---

## 2. How much work is done

### Where we are on the road

![Roadmap of the ten steps, with steps 1–4 done or mostly done and step 5 next](docs/what_to_do_next/fig_c_roadmap.png)

*Figure B. The ten steps of the project. Steps 1–4, the planning and tools, are done or nearly done. Steps 5–10,
the real data and results, are still ahead.*

### Progress in numbers

Every number here is counted from the project files. Re-running `docs/what_to_do_next/make_figures.py` updates the
chart.

![Progress bars for each part of the work](docs/what_to_do_next/fig_b_progress.png)

*Figure C. Progress on each part of the work. The bars above the dashed line are the planning and tools; the bars
below are the data collection and results, which have not started.*

### What we have finished

| Done | What it is | Where |
|---|---|---|
| ✅ **The paper (15 pages)** | Sections I–XI, Tables I–X, Figures 1–4 and 87 references. The text fills exactly 15 pages before the references. | `Who Builds the Yardstick Systematic Review….docx` |
| ✅ **Supplementary material** | S1 search strings for every database, S2 coding rules, S3 pilot description, S4 empty result tables | `Who Builds the Yardstick - Supplementary Material.docx` |
| ✅ **Related-paper pool** | 220 papers and sources scored 0–10; 204 downloaded, 14 still to get, 2 not needed (books) | spreadsheet and `papers/` |
| ✅ **Fact-checking** | 51 numbers the paper takes from other studies. 47 were found in the source text and 1 recomputed from Epoch AI's raw data; 3 have no local copy | `comparison/data/claims_register.csv` |
| ✅ **Comparison notebook** | Rebuilds every table and figure and checks the Word paper against them: 21 checks pass, 1 warning, 0 failures | `comparison/comparison.ipynb` |
| ✅ **Five case studies** | FrontierMath, Llama 4 on LMArena, SWE-bench Verified, GSM1k and the Open LLM Leaderboard, each with dated sources | Table VII, `papers/_logs/case_study_fact_sheet.md` |
| 🟡 **Analysis code** | RQ1–RQ5, PRISMA counts and coder reliability. It found the effects built into a fake test dataset, but RQ0 and a few extras are not coded yet. | `main_analysis/` |
| ✅ **GitHub** | Everything is on the `main` branch | github.com/AREEB-08/LLM-BENCHMARK-REVIEW |

### What we have *not* done yet

- No real data: no database search, no screening and no coding of benchmarks yet.
- The pilot (Table VIII) has not been run, so its 9 cells are empty.
- The plan is not yet registered on OSF.
- So **nothing in the paper is a finding yet.** Every result is a `[TBD]` placeholder, and the test outputs in
  `main_analysis/` come from fake data.

---

## 3. What to do next

### The steps in order

| # | Step | What exactly to do | Result | Fills in the paper |
|---|---|---|---|---|
| 0 | **Decide GitHub visibility** | The repository is public, including the unpublished paper and about 185 copyrighted PDFs. Either make it private, or remove `papers/` from its history. | A safe repository | — |
| 1 | **Get the last 13 papers** | Open the links in `papers/_logs/NEEDS_BROWSER.md` in a browser (6 are free; the rest need university access). Save each into `papers/` and add its file name to the **Local file** column. The 14th row is the Benchmarking-Cultures-25 dataset, which step 2 downloads. | Complete pool | — |
| 2 | **Run the pilot** on Benchmarking-Cultures-25 (231 benchmarks, 139 model releases, 11 companies, 2025) | Write `pilot_home_bias.py`, which the supplement describes but which does not exist yet. A quicker route is `main_analysis/from_benchmarking_cultures.py` followed by `main_analysis.py --rq 1,2 --static-pool`. Check first that it reproduces the published industry shares (43.9% and 49.3%). Also decide which permutation test to report: Section VII says 10,000 shuffles, but S3 says an exact test over all 330 ways. Make the two agree. | First real test of home bias (H2) | Table VIII (9 cells) |
| 3 | **Finish the code** | Add the RQ0 design fields (task format, scoring method, live or static, size, contamination defence) to `templates/benchmarks.csv`. Then code the RQ0 trends, the RQ3 succession network, the regional activity index and the top-three-country share. Test everything on the fake data. | Code covers every RQ | Tables S4a and S4c |
| 4 | **Fix the rules and register on OSF** | Decide the saturation rule (the paper follows Akhtar et al. with a 90% check; the code's default is 95%), the 12-month retirement rule, the "behind" margin and the reference region. Write them into the OSF preregistration **before screening starts**. | OSF registration | OSF DOI and date (Section III) |
| 5 | **Build the company panel** | Companies with a notable model in Epoch AI's database or in the LMArena top 50 (2023–2026), topped up to at least 2 companies for every world region that has an AI builder | List of companies and countries | "n builders in n countries" (abstract and Section III-B, 4 values) |
| 6 | **Search** | Run the S1 search strings on arXiv, OpenReview, the ACL Anthology, IEEE Xplore, Scopus and Semantic Scholar, plus the company reports. Remove duplicates. Note: the study period ends on **31 December 2026**, so the final search must run in early 2027. | `screening_log.csv` | Top of the PRISMA diagram |
| 7 | **Screen** | Two reviewers screen independently. Start with a practice round of 200 records and continue only when agreement (Cohen's κ) reaches 0.70. Screen titles and abstracts first, then full texts. An AI tool may rank records but may only exclude them if it finds 95% of the relevant ones. | Included benchmarks and reports | PRISMA diagram (Fig. 3); "n benchmarks" in Table I |
| 8 | **Code the data** | Two coders fill the sheets in `templates/` (benchmarks, authors, companies, releases, reported scores, independent scores, agent checklist). Any field with agreement below α = 0.67 gets a clearer rule and is coded again. | `coded_data/` | Reliability numbers |
| 9 | **Run the analysis** | `python main_analysis.py --data-dir coded_data --out results`, plus the RQ0 code from step 3. Make the five planned result figures listed in S4. | `results/RESULTS.md`, tables and figures | Tables S4a–S4c, abstract and conclusion headlines |
| 10 | **Finish and submit** | Fill every `[TBD]`, cutting other text so the paper stays at 15 pages. Re-run the notebook until every check passes. Add a licence and publish the dataset with a DOI. Fill in the disclosures, then submit. | Submitted paper | Disclosures (3 values) |

Steps 0–4 can start now. Steps 2, 3 and 5 can run at the same time. Steps 6–10 must happen in order.

### The screening funnel we will fill

Steps 6 and 7 fill this diagram. Every `n = [TBD]` becomes a real count.

![PRISMA flow diagram with empty counts](comparison/figures/fig3_prisma.png)

*Figure 3 of the paper (PRISMA 2020 flow diagram), from `comparison/data/fig3_prisma_counts.csv`.*

### The 20 placeholders and which step fills each

| Where in the paper | Placeholder | How many | Filled by step |
|---|---|---|---|
| Abstract | number of companies; number of countries | 2 | 5 |
| Abstract | one headline finding per RQ, with its number | 1 | 9 |
| Table I, last row | number of benchmarks in this review | 1 | 7 |
| Section III (start) | OSF DOI and registration date | 1 | 4 |
| Section III-B | number of companies; number of countries | 2 | 5 |
| Table VIII | pilot results for China and the West | 9 | 2 |
| Section X, Disclosures | competing interests; use of generative AI; data and code link with DOI | 3 | 10 |
| Section XI, Conclusion | two sentences with the headline findings | 1 | 9 |
| **Total** | | **20** | |

The PRISMA diagram (Fig. 3) and the supplement tables S4a–S4c also have empty cells, filled by steps 6–9.

> **The page budget is full.** The text already fills exactly 15 pages. When real numbers and sentences go in, cut
> the same amount somewhere else, then check the page count in the notebook (check E6).

### Checklist to tick off

- [ ] 0. Decide GitHub visibility (private, or remove the PDFs)
- [ ] 1. Get the 13 remaining papers
- [ ] 2. Run the pilot and fill Table VIII; make the permutation test in Section VII and S3 agree
- [ ] 3. Add RQ0, succession, activity index and top-three share to the code and templates
- [ ] 4. Fix the analysis rules and register on OSF
- [ ] 5. Build the company panel
- [ ] 6. Run the searches (early 2027, after the study period ends)
- [ ] 7. Screen with two reviewers (κ ≥ 0.70)
- [ ] 8. Code the data with two coders (α ≥ 0.67)
- [ ] 9. Run the analysis and make the five result figures
- [ ] 10. Fill all 20 `[TBD]`, keep 15 pages, all notebook checks passing, add a licence, submit

---

## 4. Project structure

### The folder

```text
LLM-BENCHMARK-PAPER/
├── Who Builds the Yardstick Systematic Review of LLM and Agent Benchmarks.docx   ← THE PAPER (15 pages)
├── Who Builds the Yardstick - Supplementary Material.docx                        ← S1–S4
├── README.md                     ← short guide to the repository
├── what_to_do_next.md            ← this file
├── LLM benchmark review - related papers scored.xlsx   ← list of all 220 related papers
├── Related papers scored - LLM benchmark review.pdf    ← older PDF export of that list (11 Dec)
│
├── comparison/                   ← CHECKING: rebuilds and checks every table and figure
│   ├── comparison.ipynb          ← run this after every change to the paper
│   ├── data/                     ← one CSV per table/figure + claims_register.csv
│   ├── figures/                  ← Figs 1–4 (PNG, 300 dpi)
│   └── tables/                   ← all_tables.xlsx + check results
│
├── main_analysis/main_analysis/  ← RESULTS: analysis code for RQ1–RQ5
│   ├── main_analysis.py          ← the analysis
│   ├── from_benchmarking_cultures.py  ← turns the 2025 dataset into our format (for the pilot)
│   ├── templates/                ← empty coding sheets (copy to coded_data/ and fill)
│   ├── synthetic_data/           ← FAKE test data
│   └── synthetic_results/        ← what the code produced from the fake data (NOT results)
│
├── papers/                       ← SOURCES
│   ├── pool/   (115 files)       ← papers from the scored list
│   ├── new/    (66 files)        ← papers added in the latest revision
│   ├── grey/   (45 files)        ← company posts, leaderboards, news
│   └── _logs/                    ← download logs, NEEDS_BROWSER.md, case-study fact sheet
│
├── docs/what_to_do_next/         ← the figures in this file and the script that makes them
└── _backup/                      ← earlier versions of the paper and the spreadsheet
```

### How the pieces fit together

![How data, notebook, analysis code and paper connect](docs/what_to_do_next/fig_d_structure.png)

*Figure D. Part A works now: the CSV files and downloaded sources go into the notebook, which makes the figures
and tables and checks the Word paper. Part B starts after the data are coded: the coded sheets go into the
analysis code, which produces the results that fill the paper.*

### "I want to…" → "go to…"

| I want to… | Go to |
|---|---|
| read the paper | `Who Builds the Yardstick Systematic Review….docx` |
| change a table or figure | its CSV in `comparison/data/`, then re-run `comparison/comparison.ipynb`, then update the Word file |
| check that the paper is still correct | run `comparison/comparison.ipynb` and look at `comparison/tables/check_summary.csv` |
| see where a number in the paper comes from | `comparison/data/claims_register.csv` (source and local file for each number) |
| find a related paper | the spreadsheet (**Local file** column), then `papers/` |
| see which papers are still missing | `papers/_logs/NEEDS_BROWSER.md` |
| start coding data | copy `main_analysis/main_analysis/templates/` to `coded_data/` and read that folder's README |
| run the analysis | `main_analysis/main_analysis/README.md` (use pandas 2.x) |
| get back an older version | `_backup/` or the GitHub history |

---

## 5. Rules to keep

1. **15 pages before the references.** Re-check the page count (notebook check E6) after every text change.
2. **Never edit a table by hand in Word.** Change the CSV in `comparison/data/`, re-run the notebook and copy the
   new table across. Otherwise the paper and the data drift apart.
3. **Every number from another paper goes in `claims_register.csv`**, with its source and a downloaded copy, so the
   notebook can check it.
4. **No real result before the data are coded.** Values stay `[TBD]` until they come from coded data under the
   registered plan. Fake-data outputs are never quoted.
5. **Register before screening.** The analysis rules (step 4) are fixed on OSF before anyone screens or looks at
   real results.
6. **Save a backup before big changes** in `_backup/`, with the date in the file name.
