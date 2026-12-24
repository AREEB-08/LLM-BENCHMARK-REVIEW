# Results for Section VII and Supplementary S4

> **SYNTHETIC DATA - NOT RESULTS.** These numbers only test the code.

Data: synthetic_data; observation window ends 2026-12-31.

## PRISMA flow and reliability

Fig. 3 (PRISMA) counts:
| stage | n |
|---|---|
| Records identified | 2400 |
| Duplicates removed | 602 |
| Records screened (title/abstract) | 1798 |
| Excluded at title/abstract | 1516 |
| Full texts assessed | 282 |
| Full texts excluded | 116 |
| Studies included | 166 |

| source_db | identified |
|---|---|
| ACL Anthology | 300 |
| ACM DL | 292 |
| Google Scholar | 295 |
| IEEE Xplore | 294 |
| OpenReview | 318 |
| Scopus | 302 |
| Springer | 304 |
| arXiv | 295 |

Full-text exclusion reasons:
| reason | n |
|---|---|
| EC-1 | 32 |
| EC-5 | 23 |
| EC-2 | 23 |
| EC-4 | 19 |
| EC-3 | 19 |

- Screening agreement (title/abstract): Cohen's kappa = 0.76 on 1798 double-screened records.
- Screening agreement (full text): Cohen's kappa = 0.81 on 282 double-screened records.
Coding reliability by field (Section IV):
| field | n_items | pct_agreement | cohen_kappa | kripp_alpha |
|---|---|---|---|---|
| construction | 60 | 1.0 | 1.0 | 1.0 |
| is_agentic | 60 | 0.917 | 0.833 | 0.834 |
| lead_country_iso3 | 60 | 0.9 | 0.892 | 0.893 |
| lead_org_sector | 60 | 0.9 | 0.846 | 0.847 |


## RQ1 - Geography and sector of benchmark builders

Benchmarks coded: 220; author-affiliation rows: 1120; countries: 16.
Table S4b (fractional counting, M49 regions):
| m49_region | m49_subregion | fractional_count | share_pct |
|---|---|---|---|
| Americas | Northern America | 92.271 | 41.942 |
| Asia | Eastern Asia | 57.761 | 26.255 |
| Europe | Western Europe | 16.98 | 7.718 |
| Asia | Southern Asia | 15.677 | 7.126 |
| Asia | Western Asia | 11.352 | 5.16 |
| Europe | Northern Europe | 9.771 | 4.442 |
| Africa | Sub-Saharan Africa | 6.976 | 3.171 |
| Asia | South-eastern Asia | 6.968 | 3.167 |
| Americas | Latin America and the Caribbean | 2.243 | 1.019 |

Top 10 countries:
| country | full_count | fractional_count | fractional_share_pct |
|---|---|---|---|
| United States | 137 | 85.325 | 38.784 |
| China | 82 | 47.458 | 21.572 |
| India | 33 | 15.677 | 7.126 |
| United Kingdom | 24 | 9.771 | 4.442 |
| Singapore | 12 | 6.968 | 3.167 |
| Canada | 15 | 6.946 | 3.157 |
| Germany | 19 | 6.505 | 2.957 |
| United Arab Emirates | 15 | 5.975 | 2.716 |
| France | 10 | 5.817 | 2.644 |
| Israel | 11 | 5.377 | 2.444 |

- Concentration: HHI = 0.211; top-5 countries hold 75.1% of fractional credit; Gini = 0.57.
- Lead-author country equals lead-organisation HQ country for 94.1% of benchmarks (n = 220); the rest are cross-border builds.
Sectors:
| sector | fractional_count | share_pct |
|---|---|---|
| academia | 123.625 | 56.193 |
| industry | 72.829 | 33.104 |
| nonprofit | 23.546 | 10.703 |

World Bank income groups:
| wb_income | fractional_count | share_pct |
|---|---|---|
| SYNTH-high | 147.645 | 67.111 |
| SYNTH-other | 72.355 | 32.889 |


## RQ2 - Home bias in adoption, and RQ4b - over-reporting of self-built benchmarks

Risk set: 9816 release x candidate-benchmark pairs from 133 releases by 14 builders; 1171 reported.
Share of reported benchmarks by origin region (rows: builder HQ region, %):
| b_m49_region | Africa | Americas | Asia | Europe |
|---|---|---|---|---|
| Americas | 5.1 | 58.7 | 28.7 | 7.5 |
| Asia | 3.5 | 30.5 | 55.9 | 10.1 |
| Europe | 6.0 | 19.3 | 31.3 | 43.4 |

Same, for the candidate pool (what builders could have reported, %):
| b_m49_region | Africa | Americas | Asia | Europe |
|---|---|---|---|---|
| Americas | 4.5 | 44.5 | 39.5 | 11.4 |
| Asia | 4.5 | 44.7 | 39.0 | 11.8 |
| Europe | 6.2 | 40.2 | 40.0 | 13.6 |

Table S4c - key estimates (odds ratios):
| model | term | odds_ratio | ci_low | ci_high | p_value |
|---|---|---|---|---|---|
| RQ2/RQ4b GEE (builder clusters) | same_region | 2.088 | 1.677 | 2.599 | 0.0 |
| RQ2/RQ4b GEE (builder clusters) | self_built | 2.537 | 1.079 | 5.967 | 0.033 |
| RQ2 robustness: same country | same_country | 1.696 | 1.394 | 2.062 | 0.0 |
| RQ2 robustness: same country | self_built | 2.533 | 1.081 | 5.934 | 0.032 |
| RQ2 robustness: same M49 sub-region | same_subregion | 1.818 | 1.497 | 2.208 | 0.0 |
| RQ2 robustness: same M49 sub-region | self_built | 2.527 | 1.072 | 5.957 | 0.034 |
| Mixed logit, random intercepts builder + benchmark (VB) | same_region | 2.164 | 1.974 | 2.372 |  |
| Mixed logit, random intercepts builder + benchmark (VB) | self_built | 3.698 | 2.2 | 6.217 |  |

- Builder-level permutation test (2000 permutations of builder regions): mean excess home-region share = 17.8 percentage points, one-sided p = 0.0005 (smallest possible 0.0005).
RQ4b - self-built benchmarks, reported vs available (by builder):
| builder_id | self_built_share_reported_pct | self_built_share_pool_pct | ratio_obs_to_pool |
|---|---|---|---|
| B_ae1 | 0.0 | 0.0 |  |
| B_cn1 | 0.0 | 0.7 | 0.0 |
| B_cn2 | 0.0 | 0.0 |  |
| B_cn3 | 5.4 | 1.7 | 3.1 |
| B_cn4 | 12.6 | 2.1 | 6.1 |
| B_fr1 | 2.8 | 1.0 | 2.7 |
| B_gb1 | 2.1 | 0.3 | 7.7 |
| B_in1 | 2.8 | 0.7 | 4.1 |
| B_kr1 | 0.0 | 0.2 | 0.0 |
| B_us1 | 0.0 | 2.2 | 0.0 |
| B_us2 | 2.9 | 1.5 | 1.9 |
| B_us3 | 6.1 | 1.4 | 4.4 |
| B_us4 | 0.0 | 0.0 |  |
| B_us5 | 0.0 | 0.0 |  |


## RQ3 - Life cycle: time to saturation and to retirement

Saturation rule: 'either' (ceiling fraction 0.95, top-5 spread within 2 SE). Benchmarks: 220; saturated: 63 (28.6%); retired (>= 365 days unused or coded): 65.
- Median time to saturation not reached (fewer than half saturated).
- Share saturated within 1 year(s): 8.5%
- Share saturated within 2 year(s): 10.3%
- Share saturated within 3 year(s): 25.0%
Log-rank tests:
| comparison | n_yes | n_no | chi2 | p_value |
|---|---|---|---|---|
| Expert-curated | 92 | 128.0 | 0.673 | 0.412 |
| Public test set | 176 | 44.0 | 1.381 | 0.24 |
| Agentic | 47 | 173.0 | 0.336 | 0.562 |
| Origin region (all) | 220 |  | 1.038 | 0.792 |

Cox model for saturation (HR > 1 = saturates sooner; reference region: Americas; concordance 0.60):
| covariate | hazard_ratio | ci_low | ci_high | p_value |
|---|---|---|---|---|
| expert_curated | 0.849 | 0.51 | 1.414 | 0.529 |
| public_test_set | 1.564 | 0.755 | 3.239 | 0.229 |
| is_agentic | 1.281 | 0.683 | 2.406 | 0.44 |
| native_construction | 0.9 | 0.49 | 1.652 | 0.734 |
| industry_lead | 1.1 | 0.667 | 1.814 | 0.709 |
| region_Africa | 1.301 | 0.446 | 3.789 | 0.63 |
| region_Asia | 1.071 | 0.614 | 1.87 | 0.808 |
| region_Europe | 1.414 | 0.655 | 3.053 | 0.377 |

- Proportional-hazards check: no violations at p < 0.05.
- Cumulative incidence at 2 years, saturated first: 10.3% (Aalen-Johansen).
- Cumulative incidence at 2 years, retired before saturating: 11.1% (Aalen-Johansen).

## RQ4a - Dropping a benchmark after falling behind (discrete-time hazard)

Panel: 950 builder x benchmark x release spells; drops: 424; spells where the builder was behind (> 1.0 points): 645.
| behind_prev | sum | count | drop_rate_pct |
|---|---|---|---|
| 0.0 | 139.0 | 305.0 | 45.6 |
| 1.0 | 285.0 | 645.0 | 44.2 |

| model | term | odds_ratio | ci_low | ci_high | p_value |
|---|---|---|---|---|---|
| RQ4a GEE (builder clusters) | behind_prev | 0.991 | 0.736 | 1.334 | 0.951 |
| RQ4a GEE (builder clusters) | saturated_prev | 1.377 | 1.054 | 1.799 | 0.019 |
| RQ4a GEE (builder clusters) | spell_index | 0.947 | 0.879 | 1.02 | 0.152 |


## RQ4c - Self-reported vs independent scores

Matched pairs: 592 (130 models, 146 benchmarks, 14 builders).
- Bland-Altman: mean difference (self - independent) = 0.74 points; 95% limits of agreement -1.24 to 2.73.
- Random-effects pooled difference = 0.74 points (95% CI 0.63 to 0.86); tau^2 = 0.00; I^2 = 0%.
- Discrepant pairs (|z| > 1.96): 14 of 592 (2.4%); of these, 14 favour the builder (binomial p = 0.000).
By builder HQ region:
| builder_region | pairs | pooled_diff | ci_low | ci_high | I2_pct | discrepant_pct |
|---|---|---|---|---|---|---|
| Americas | 254 | 0.79 | 0.61 | 0.96 | 0.0 | 3.15 |
| Asia | 292 | 0.68 | 0.52 | 0.84 | 0.0 | 1.71 |
| Europe | 46 | 0.91 | 0.5 | 1.32 | 0.0 | 2.17 |


## RQ5 - Agentic benchmarks: reporting completeness and quality

Agentic benchmark reports by builders: 248 (from 101 releases).
| item | yes | n | pct | ci_low | ci_high |
|---|---|---|---|---|---|
| scaffold reported | 179 | 248 | 72.2 | 66.3 | 77.4 |
| attempts reported | 95 | 248 | 38.3 | 32.5 | 44.5 |
| cost reported | 46 | 248 | 18.5 | 14.2 | 23.9 |
| ci reported | 35 | 248 | 14.1 | 10.3 | 19.0 |

Reports with all four items (scaffold, attempts, cost, CI), by builder region:
| b_m49_region | sum | count | pct_all_four |
|---|---|---|---|
| Americas | 0 | 97 | 0.0 |
| Asia | 1 | 143 | 0.7 |
| Europe | 0 | 8 | 0.0 |

ABC audit of 47 agentic benchmarks (component scores, 0-1):
| index | count | mean | std | min | 50% | max |
|---|---|---|---|---|---|---|
| abc_task_validity | 47.0 | 0.79 | 0.16 | 0.6 | 0.8 | 1.0 |
| abc_outcome_validity | 47.0 | 0.73 | 0.2 | 0.5 | 0.75 | 1.0 |
| abc_reporting | 47.0 | 0.7 | 0.22 | 0.4 | 0.8 | 1.0 |

- Benchmarks failing at least one outcome-validity item: 34 of 47 (72.3%).
