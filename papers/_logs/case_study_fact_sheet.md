# Case-study fact sheet: "Who Builds the Yardstick?"

Compiled 24 December 2026. Every fact below was checked against the source named next to it. Archived copies are in `E:\LLM-BENCHMARK-PAPER\papers\grey\` (see `grey_log.csv`).

Confidence labels:
- **verified-primary**: read in the organisation's own publication, paper or data.
- **verified-secondary**: the primary source could not be read, so the fact rests on consistent reputable reporting or on a staff member's post.
- **could-not-verify**: no reliable source was found.

Lines marked **CORRECTION** flag something in the brief that is wrong or needs rewording.

---

## 1. FrontierMath (Epoch AI)

| Fact | Date | Source | Confidence |
|---|---|---|---|
| Paper "FrontierMath: A Benchmark for Evaluating Advanced Mathematical Reasoning in AI" was first posted as arXiv 2411.04872 v1. Epoch's own post calls this "the benchmark announcement in November 2024". | 7 Nov 2024 (v1, 17:07 UTC) | https://arxiv.org/abs/2411.04872 (submission history: v1 7 Nov; v2 13 Nov; v3 14 Nov; v4 22 Nov 2024; v5 20 Dec 2024; v6 28 Aug 2025; v7 23 Dec 2025) | verified-primary |
| First disclosure of OpenAI funding: v5 differs from v4 only by one added sentence in the first-page acknowledgements: *"We gratefully acknowledge OpenAI for their support in creating the benchmark."* It says nothing about ownership or data access. | 20 Dec 2024 (v5, 03:27 UTC) | https://arxiv.org/abs/2411.04872v5 (v4 and v5 PDFs diffed) | verified-primary |
| Epoch says it got OpenAI's permission to disclose "ahead of the o3 announcement, and updated our paper and publicly announced the partnership. At that point, we didn't clarify the data access and ownership agreement with OpenAI." | statement of 23 Jan 2025 | https://epoch.ai/blog/openai-and-frontiermath | verified-primary |
| The controversy began with a contractor's LessWrong post ("Meemi"): *"FrontierMath was funded by OpenAI"*, and *"The contractors were also not communicated to about OpenAI funding on December 20th."* | 18 Jan 2025 (13:19 UTC) | https://www.lesswrong.com/posts/cu2E8wgmbdZbqeWqb/meemi-s-shortform | verified-primary (for what the post says) |
| Tamay Besiroglu replied that Epoch "made a mistake" in not being more transparent, that OpenAI has a "verbal agreement" not to use the problems for training, and that OpenAI had been "fully supportive of our decision to maintain a separate, unseen holdout set". | c. 19 Jan 2025 | TechCrunch, 19 Jan 2025: https://techcrunch.com/2025/01/19/ai-benchmarking-organization-criticized-for-waiting-to-disclose-funding-from-openai/ (the reply itself was not retrieved) | verified-secondary |
| **Formal statement**, "Clarifying the creation and use of the FrontierMath benchmark" (Besiroglu & Sevilla): *"OpenAI commissioned Epoch AI to produce 300 advanced math problems ... OpenAI retains ownership of these questions and has access to the problems and solutions, with the exception of a holdout set."* Epoch may publish evaluations but *"cannot share the questions and answers with other parties without written permission from OpenAI."* | 23 Jan 2025 | https://epoch.ai/blog/openai-and-frontiermath | verified-primary |
| **Holdout set:** *"We are finalizing a 50-problem set for which OpenAI will only receive the problem statements and not the solutions."* So in January 2025 the holdout was still being finalised, and OpenAI would get its statements but not its solutions. Today Tiers 1-3 are 300 problems: 10 public (frontiermath-2025-02-28-public) and 290 private. The benchmark page says OpenAI "has exclusive access to a subset of the benchmark". | 23 Jan 2025; page retrieved 24 Dec 2026 | https://epoch.ai/blog/openai-and-frontiermath ; https://epoch.ai/benchmarks/frontiermath-tiers-1-3-v1 | verified-primary |
| **Were mathematicians told?** Not systematically: *"Our agreement did not prevent us from disclosing to our contributors that this work was sponsored by an AI company. Many contributors were unaware of these details, and our communication with them should have been more systematic and transparent."* Epoch also says a pilot was funded by Nat Friedman, and that OpenAI commissioned further, harder problems (later Tier 4). | 23 Jan 2025 | same | verified-primary |
| **OpenAI's o3 claim:** in the 12 Days of OpenAI livestream, o3 was presented at **25.2%** on FrontierMath (Mark Chen: "over 25%", with aggressive test-time compute settings), against "less than 2%" for other models. | 20 Dec 2024 | Primary is the livestream video, which I did not transcribe: https://www.youtube.com/watch?v=SKBG1sqdyIU . Reported the same day by TechCrunch: https://techcrunch.com/2024/12/20/openai-announces-new-o3-model | verified-secondary |
| **Epoch's independent evaluation** of the released o3 (o3-2025-04-16), announced in an X thread: about **10%** on frontiermath-2025-02-28-private (290 problems). Exact values from Epoch's own data: o3 high 10.3%, medium 10.0%, low 10.3%; o4-mini high 17.2%, medium 19.3%, low 9.7%. | 18 Apr 2025 (thread 23:49 UTC) | Thread: https://x.com/EpochAIResearch/status/1913379475468833146 ; data: Epoch benchmark_data.zip, Internet Archive copy of 10 May 2025 (archived as G005_..._benchmark-data-snapshot-20250510.zip, file benchmarks_runs.csv) | verified-primary |
| **Reasons Epoch gives for the gap:** *"The difference between our results and OpenAI's might be due to OpenAI evaluating with a more powerful internal scaffold, using more test-time compute, or because those results were run on a different subset of FrontierMath (the 180 problems in frontiermath-2024-11-26 vs the 290 problems in frontiermath-2025-02-28-private)."* Epoch also says "we were not involved in running these evaluations". | page text, retrieved 24 Dec 2026 | https://epoch.ai/benchmarks/frontiermath-tiers-1-3-v1 (methodology section) | verified-primary |
| ARC Prize said the public o3 "is a different model [...] tuned for chat/product use" and that "All released o3 compute tiers are smaller than the version we [benchmarked]". OpenAI's Wenda Zhou said production o3 is "more optimized for real-world use cases". | 16 Apr 2025 (ARC Prize post) | TechCrunch, 20 Apr 2025: https://techcrunch.com/2025/04/20/openais-o3-ai-model-scores-lower-on-a-benchmark-than-the-company-initially-implied (links x.com/arcprize/status/1912567067024453926) | verified-secondary |

**CAUTION:** Epoch's hub now shows higher o3 scores (high 18.7%, medium 16.9%, low 9.7%; o4-mini high 24.8%). These come from re-runs after Epoch raised the token budget 10x on 13 Nov 2025 (benchmark v1.1.0; see the changelog on the FrontierMath page). Write "about 10% in Epoch's April 2025 evaluation". Do not quote the hub's current number as the April result.

**CORRECTION:** "A footnote added around 20 Dec 2024" is right on the date. Strictly, though, it is a one-sentence acknowledgement in arXiv v5 and mentions neither data access nor ownership; those were first spelled out on 23 Jan 2025. Also, "OpenAI has access to much of the problems and solutions" should read "to the problems and solutions of the 300 commissioned problems, except a 50-problem holdout whose statements (but not solutions) OpenAI receives".

---

## 2. Llama 4 on LMArena

| Fact | Date | Source | Confidence |
|---|---|---|---|
| Llama 4 Scout and Maverick released (blog dated Saturday 5 April 2025). | 5 Apr 2025 | https://ai.meta.com/blog/llama-4-multimodal-intelligence/ | verified-primary |
| Meta's claim: *"Llama 4 Maverick offers a best-in-class performance to cost ratio with an experimental chat version scoring ELO of 1417 on LMArena."* The blog does not name the variant or give a rank. | 5 Apr 2025 | same | verified-primary |
| Exact name of the ranked variant: **Llama-4-Maverick-03-26-Experimental** (key `llama-4-maverick-03-26-experimental`, licence "N/A"). The public model is listed as **Llama-4-Maverick-17B-128E-Instruct**. | LMArena snapshot of 16 Apr 2025 | https://huggingface.co/spaces/lmarena-ai/chatbot-arena-leaderboard (file leaderboard_table_20250416.csv) | verified-primary |
| The experimental variant *"ranks second on LM Arena"*. The chart on Meta's Llama website disclosed testing of *"Llama 4 Maverick optimized for conversationality"*. Meta's blog calls it an "experimental chat version". | 5-6 Apr 2025 | TechCrunch, 6 Apr 2025: https://techcrunch.com/2025/04/06/metas-benchmarks-for-its-new-ai-models-are-a-bit-misleading (LMArena's own launch post was not retrieved) | verified-secondary |
| "Behind Gemini 2.5 Pro" and "5th with style control" appear only in aggregator reports. LMArena's 8 Apr thread does say *"style and model response tone was an important factor (demonstrated in style control ranking)"*. | Apr 2025 | aggregators; LMArena thread (G003) | could-not-verify (the "behind Gemini 2.5 Pro" and "5th" details) |
| **LMArena statement** (X thread). It released "2,000+ head-to-head battle results for public review" and said: *"Meta's interpretation of our policy did not match what we expect from model providers. Meta should have made it clearer that 'Llama-4-Maverick-03-26-Experimental' was a customized model to optimize for human preference. As a result of that we are updating our leaderboard policies to reinforce our commitment to fair, reproducible evaluations so this confusion doesn't occur in the future."* It also said it was adding the HF version of Maverick to the Arena. | posted 8 Apr 2025, 00:08 UTC (= 7 Apr 2025, 17:08 US Pacific) | https://x.com/lmarena_ai/status/1909397817434816562 (account now @arena). First post via X oEmbed; full thread via Thread Reader mirror and Simon Willison's capture (all archived as G003). | verified-primary (first post); wording of the follow-up post verified-secondary (two independent verbatim captures) |
| The released model (Llama-4-Maverick-17B-128E-Instruct) *"was ranked below models including OpenAI's GPT-4o, Anthropic's Claude 3.5 Sonnet, and Google's Gemini 1.5 Pro"*. | as of 11 Apr 2025 | TechCrunch, 11 Apr 2025: https://techcrunch.com/2025/04/11/metas-vanilla-maverick-ai-model-ranks-below-rivals-on-a-popular-chat-benchmark/ | verified-secondary |
| The widely repeated **"32nd place"** traces only to a user's X post embedded by TechCrunch (@pigeon__s, 11 Apr 2025), not to LMArena. LMArena's dated rating files (elo_results_20250416.pkl etc.) exist, but they are Python pickles, which can run code when opened, so I did not load them. | 11 Apr 2025 | as above | **could-not-verify** (primary) |
| **Meta responses.** (a) A Meta spokesperson: *"'Llama-4-Maverick-03-26-Experimental' is a chat optimized version we experimented with that also performs well on LM Arena. We have now released our open source version and will see how developers customize Llama 4 for their own use cases."* (b) Ahmad Al-Dahle (VP GenAI) posted on X that claims Meta trained on test sets were "simply not true"; he attributed mixed quality to implementations needing to stabilise. | (a) 11 Apr 2025; (b) 7 Apr 2025 | (a) TechCrunch 11 Apr 2025 (above); (b) TechCrunch 7 Apr 2025: https://techcrunch.com/2025/04/07/meta-exec-denies-the-company-artificially-boosted-llama-4s-benchmark-scores/ | verified-secondary |
| Yann LeCun later told the Financial Times that results were "fudged a little bit". | reported later; date not checked | secondary reports only | could-not-verify |

**CORRECTION:** Release date 5 April 2025 and the variant name are correct. If you date LMArena's statement, use **8 April 2025 (UTC)**: US outlets may say 7 April (Pacific time). Do not print "32nd" as LMArena's figure. Safer wording: "ranked below months-old models such as GPT-4o, Claude 3.5 Sonnet and Gemini 1.5 Pro".

---

## 3. SWE-bench Verified

| Fact | Date | Source | Confidence |
|---|---|---|---|
| OpenAI introduced SWE-bench Verified (with the SWE-bench authors), a 500-sample human-validated subset. | 13 Aug 2024 | https://openai.com/index/introducing-swe-bench-verified/ | verified-primary |
| Validation: *"We worked with 93 software developers experienced in Python ... We annotated 1,699 random samples from the SWE-bench test set"*. *"each sample is labeled 3 times by separate annotators"*, using the highest-severity label. Any sample flagged by any one annotator (severity 2+ on problem statement or FAIL_TO_PASS tests, or another major issue) was removed. 68.3% were filtered out, and 500 samples were drawn from the rest. | 13 Aug 2024 | same | verified-primary |
| **"Why SWE-bench Verified no longer measures frontier coding capabilities"** (URL slug and page title: "Why we no longer evaluate SWE-bench Verified"). | **23 Feb 2026** | https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/ | verified-primary |
| Audit: *"We conducted an audit of 138 SWE-bench Verified problems that OpenAI o3 did not consistently solve over 64 independent runs. Each case was independently reviewed by at least six experienced software engineers."* (138 = 27.6% of the 500.) *"59.4% of the 138 problems contained material issues in test design and/or problem description"*: 35.5% "narrow" tests, 18.8% "wide" tests, 5.1% miscellaneous. The summary phrasing is: *"at least 59.4% of the audited problems have flawed test cases that reject functionally correct submissions"*. | 23 Feb 2026 | same | verified-primary |
| Contamination: all frontier models tested (GPT-5.2-Chat, Claude Opus 4.5 and Gemini 3 Flash Preview, probed by GPT-5) could reproduce gold patches or verbatim problem details for some tasks. OpenAI stopped reporting the benchmark: *"we have stopped reporting SWE-bench Verified scores, and we recommend that other model developers do so too."* | 23 Feb 2026 | same | verified-primary |
| Recommended instead: *"Until we have those [new uncontaminated evaluations], OpenAI recommends reporting results for SWE-bench Pro"* (the public split). OpenAI also points to privately authored evaluations such as GDPval. | 23 Feb 2026 | same | verified-primary |
| **Later reversal (R078):** "Separating signal from noise in coding evaluations". OpenAI audited SWE-Bench Pro's 731-task public split: its pipeline flagged 200 (27.4%) as broken, and human annotators 249 (34.1%). It estimates *"~30% of SWE-bench Pro tasks are broken"* and says *"we retract our earlier recommendation to adopt SWE-Bench Pro."* | **8 Jul 2026** | https://openai.com/index/separating-signal-from-noise-coding-evaluations | verified-primary |
| **Epoch AI benchmark review (R056): verdict "Flawed"** (rubric v1.0). Epoch reads OpenAI's audit as a *"floor of 16.4% of tasks broken"* and has *"reasonable confidence that over 20% of questions have scoring-based issues"*. Its threshold is fewer than 20% of questions with accuracy-affecting issues. It also cites contamination, a perfect-score reward hack found by RDI, and its own earlier review of 13 Jun 2025. | **3 Sep 2026** ("Reviewed: Sep. 3, 2026") | https://epoch.ai/benchmarks/swe-bench-verified/review | verified-primary |

**CORRECTION:** The date (23 Feb 2026), the 138 tasks and the 59.4% are right. But 59.4% covers "material issues in test design *and/or problem description*", and 5.1% of that is miscellaneous; it is not purely "flawed tests". The 138 were not simply "hard tasks": they were problems o3 failed to solve consistently over 64 runs. And if the box says OpenAI recommended SWE-bench Pro, add that OpenAI **retracted** that recommendation on 8 Jul 2026.

---

## 4. GSM1k (Zhang et al., Scale AI, 2024)

Paper: "A Careful Examination of Large Language Model Performance on Grade School Arithmetic", arXiv 2405.00332. Versions: v1 1 May 2024; v4 22 Nov 2024, the NeurIPS 2024 Datasets & Benchmarks version. Authors: H. Zhang, J. Da, D. Lee, V. Robinson, C. Wu, W. Song, et al. **The key numbers changed between versions; cite the version you use.**

| Fact | v1 (1 May 2024) | v4 (22 Nov 2024, NeurIPS) | Confidence |
|---|---|---|---|
| Number of problems | 1,250 | **1,205** | verified-primary (both PDFs) |
| Largest accuracy drop vs GSM8K | "up to 13%" | **"up to 8%"** | verified-primary |
| Families showing overfitting | "Phi and Mistral" | "Phi, Mistral and some models in the Llama family" (Fig. 1). Mistral Large is the only Mistral model with no sign of overfitting. | verified-primary |
| Families not overfitting | frontier models "(e.g. Gemini/GPT/Claude)" show minimal signs | "Gemini, GPT, and Claude show little to no signs of overfitting"; "all frontier or close-to-frontier models (including the proprietary Mistral Large)" | verified-primary |
| Correlation between a model's probability of generating GSM8K examples and its GSM8K-GSM1k gap | Spearman's r² = 0.32 | **Spearman's r² = 0.36** | verified-primary |
| Kept private? | "We do not intend to release GSM1k publicly at this time"; release promised when 3 open-source models of different lineages reach 95%, or at the end of 2025, whichever is earlier | Same intent; deadline changed to "June 2025" | verified-primary |
| **Actually released** | n/a | The full 1,205-problem set is public, not gated, on Hugging Face as `ScaleAI/gsm1k` (created 31 Mar 2025, last modified 1 Apr 2025) | verified-primary (HF API: https://huggingface.co/datasets/ScaleAI/gsm1k) |

Sources: https://arxiv.org/abs/2405.00332 ; https://arxiv.org/pdf/2405.00332v1 ; https://arxiv.org/pdf/2405.00332v4

**CORRECTION:** Do not write that GSM1k "is" private. It was withheld at publication (May 2024) and **published on 31 Mar 2025**. Say "1,205 problems" and "up to 8%" if citing the final version, or "1,250" and "13%" if citing v1.

---

## 5. Hugging Face Open LLM Leaderboard

| Fact | Date | Source | Confidence |
|---|---|---|---|
| v2 launched with the blog "Performances are plateauing, let's make the leaderboard steep again" (Fourrier et al.). HF docs: v1 was "archived" in June 2024 and replaced. | 26 Jun 2024 | https://huggingface.co/spaces/open-llm-leaderboard/blog (front matter "published: Jun 26, 2024"); https://huggingface.co/docs/leaderboards/open_llm_leaderboard/archive | verified-primary |
| Why v1 was replaced: *"Over the past year, the benchmarks we were using got overused/saturated"*, e.g. *"models are now reaching baseline human performance on HellaSwag, MMLU, and ARC"*. *"Some newer models also showed signs of contamination"*. Some benchmarks contained errors (MMLU; GSM8K's end-of-generation token). | 26 Jun 2024 | same blog | verified-primary |
| v1 benchmarks: ARC (25-shot), HellaSwag (10), MMLU (5), TruthfulQA (0), Winogrande (5), GSM8K (5). v2 benchmarks: **MMLU-Pro, GPQA, MuSR, MATH (Level 5), IFEval, BBH**, with scores normalised between the random baseline and the maximum. | 2024 | HF docs (v1); v2 blog | verified-primary |
| **Retired**, announced in pinned discussion #1135 "It's been a wild ride, folks :) (end of the Open LLM Leaderboard)" by Clémentine Fourrier. The same day a Space commit titled "Hasta la vista, leaderboard" removed the "Submit model" and "Vote" pages and retitled the page "Open LLM Leaderboard Archived". | **13 Mar 2025** (post 20:27 UTC) | https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard/discussions/1135 ; commit c9cc5ae in the Space repo | verified-primary |
| Stated reason: *"As model capabilities change (hello reasoning and LM assistants), benchmarks need to follow! The leaderboard is slowly becoming obsolete; we feel it could encourage people to hill climb irrelevant directions in the field."* | 13 Mar 2025 | same | verified-primary |
| Number of models: *"For the last 2 years, we've evaluated over 13K models"*. Fourrier's personal site says "11K", so cite the official post. | 13 Mar 2025 | same | verified-primary |

---

## 6. Papers with Code

| Fact | Date | Source | Confidence |
|---|---|---|---|
| Papers with Code (run by Meta) was sunset. A Hugging Face staff member (AK) posted: *"Hugging Face just dropped Trending Papers partnered with @AIatMeta and @paperswithcode to build a successor to papers with code (which was sunsetted yesterday)"*. | post 25 Jul 2025 12:56 UTC, so sunset **24 Jul 2025** | https://x.com/_akhaliq/status/1948729112626946080 (Internet Archive capture archived as G008) | verified-secondary |
| Internet Archive timeline for paperswithcode.com: normal page on 22 Jul 2025; redirect to github.com/paperswithcode by 25 Jul 2025 09:43 UTC; 301 redirect to https://huggingface.co/papers/trending by 19 Aug 2025. Today it returns a 302 to the same page. | 22 Jul to 19 Aug 2025 | Wayback CDX for paperswithcode.com/ ; live check 24 Dec 2026 | verified-primary (for the redirects) |
| Replacement: Hugging Face **Trending Papers** (https://huggingface.co/papers/trending). It tracks trending papers linked to code and does not reproduce PwC's task leaderboards. The data dumps now point to the HF org `pwc-archive` (paperswithcode-data README). | Jul 2025 to now | https://github.com/paperswithcode/paperswithcode-data ; https://huggingface.co/pwc-archive | verified-primary (README); scope verified-secondary |
| No formal Meta or Hugging Face shutdown notice was found. | | searched | could-not-verify (formal notice) |

**CORRECTION:** "Replaced by Hugging Face Trending Papers" is right. The date should be given as "24 July 2025 (per Hugging Face; the site redirected from 25 July)". Do not cite it as a dated formal announcement.

---

## 7. Independent evaluation sources

**Artificial Analysis.** It describes itself as "the independent optimization company for AI" and says "We run every component benchmark independently before combining its scores into the index". Its capability indexes combine its own benchmarks (e.g. AA-Omniscience, AA-Briefcase) with others. The pages I read do not state whether test sets are private or how often results refresh.
- Sources: https://artificialanalysis.ai/about ; https://artificialanalysis.ai/methodology/capability-indexes
- verified-primary (self-description)

**Scale SEAL leaderboards.** Launched 29 May 2024. Scale ranks models "using curated private datasets that can't be gamed", assessed by "verified domain experts" and "regularly updated". It says "Scale's proprietary datasets will remain private and unpublished" and are "funded and developed by Scale". The current page adds that leaderboards combine "private datasets to prevent overfitting and open-source datasets".
- **Caveat:** Scale sells data to labs. On 13 Jun 2025 it confirmed a "significant investment" from Meta, reported as a 49% non-voting stake for about $14.3B. Scale says it remains independent.
- Sources: https://scale.com/blog/leaderboard ; https://scale.com/leaderboard ; TechCrunch 13 Jun 2025: https://techcrunch.com/2025/06/13/scale-ai-confirms-significant-investment-from-meta-says-ceo-alexandr-wang-is-leaving/
- verified-primary (SEAL); Meta stake verified-secondary

**LiveBench.** v1 (arXiv 2406.19314, 27 Jun 2024; ICLR 2025) uses questions from recent sources with objective ground-truth scoring and no LLM judges. "Questions are added and updated on a monthly basis", and v1 released all questions. The board on livebench.ai is now **LiveBench 2.0**, an agentic benchmark in a sandbox. Its scored task sets are kept private: "The scored task sets are not here, because a public task is a contaminated task". v1 is frozen.
- Sources: https://arxiv.org/abs/2406.19314 ; https://github.com/LiveBench/LiveBench
- verified-primary

**Vals AI.** It calls itself "the independent evaluator of artificial intelligence". "Scores are based on our privately held test sets ... This prevents training to the test set". The test set "remains private at all times, and is the only dataset used for the proprietary benchmark results we publish". For public benchmarks (Terminal-Bench, SWE-bench, IOI) "we run every model ourselves under the same harness".
- **Caveat:** Vals also licenses a "Private Validation Set" to companies.
- Sources: https://www.vals.ai/about ; https://www.vals.ai/methodology
- verified-primary

**Epoch AI Benchmarking Hub.** For benchmarks Epoch administers: "we ran the evaluations ourselves using the settings described in our methodology". Inspect logs are public behind a CAPTCHA, "to mitigate the risk of accidental leakage". External benchmarks are taken from official leaderboards. The page is continuously updated (updated 24 Dec 2026). FrontierMath has 290 private problems.
- **Caveat:** FrontierMath is OpenAI-funded, and OpenAI has access to most of it (item 1).
- Source: https://epoch.ai/data/ai-benchmarking-dashboard
- verified-primary

**HELM (Stanford CRFM).** A "living benchmark for transparency in language models". Stanford runs standardised, multi-metric evaluations itself, and "All data and analysis are freely accessible". The scenarios mostly reuse existing public datasets, so HELM is independent in who runs it, not in test-set privacy. Paper: arXiv 2211.09110 (16 Nov 2022; TMLR 2023).
- Sources: https://crfm.stanford.edu/helm/ ; https://arxiv.org/abs/2211.09110
- verified-primary (description); the "mostly public datasets" point is from the paper

**HAL, Holistic Agent Leaderboard (Princeton SAgE).** It describes itself as "The standardized, cost-aware, and third-party leaderboard for evaluating agents". Paper arXiv 2510.11977 (13 Oct 2025): 21,730 rollouts, 9 models, 9 benchmarks, about $40,000, all logs shared. Benchmarks are public.
- **Status on 24 Dec 2026:** "We have paused updating HAL leaderboard with new models".
- Sources: https://hal.cs.princeton.edu/ ; https://arxiv.org/abs/2510.11977
- verified-primary

**Joint UK AISI / US AISI pre-deployment evaluations.**
- **Upgraded Claude 3.5 Sonnet:** published **19 Nov 2024**. Four domains: biological, cyber, software/AI development, safeguard efficacy. UK AISI's cyber suite had 47 challenges, 32 privately developed.
- **OpenAI o1:** published **18 Dec 2024**. Three domains: cyber, biological, software/AI development.
- Both: testing "during a limited period of pre-deployment access", and "findings were shared with [the developer] before the model was publicly released". Access depended on the developer's agreement.
- Sources: https://www.nist.gov/news-events/news/2024/11/pre-deployment-evaluation-anthropics-upgraded-claude-35-sonnet (PDF https://www.nist.gov/system/files/documents/2024/11/19/Upgraded%20Sonnet-Publication-US.pdf) ; https://www.nist.gov/news-events/news/2024/12/pre-deployment-evaluation-openais-o1-model (PDF https://www.nist.gov/system/files/documents/2024/12/18/US_UK_AI%20Safety%20Institute_%20December_Publication-OpenAIo1.pdf) ; UK copies at https://www.aisi.gov.uk/blog/...
- verified-primary

**US AI Safety Institute → Center for AI Standards and Innovation (CAISI).** **3 Jun 2025** (Tuesday). Secretary Lutnick "announced his plans to reform the agency formerly known as the U.S. AI Safety Institute into the Center for AI Standards and Innovation (CAISI)". CAISI stays within NIST.
- Source: https://www.commerce.gov/news/press-releases/2025/06/statement-us-secretary-commerce-howard-lutnick-transforming-us-ai (Internet Archive copy of 3 Jun 2025)
- verified-primary

**NEW, flag for the author.** NIST's pages now use **"Center for Advancing Innovation and Standards for Super Intelligence (CAISSI)"**. nist.gov/caisi has redirected to nist.gov/caissi since about 6 Oct 2026; the earliest dated NIST item with the new name is from 16 Oct 2026. I found no formal rename announcement, and NIST pages still also say "CAISI".
- Sources: https://www.nist.gov/caissi ; https://www.nist.gov/news-events/news/2026/10/key-practices-incident-readiness-and-response-super-intelligence-training
- Name: verified-primary. Exact date and legal basis: **could-not-verify**.

**UK AI Safety Institute → AI Security Institute.** **14 Feb 2025** (Friday), announced by Peter Kyle at the Munich Security Conference. Press release: "UK's AI Safety Institute becomes 'UK AI Security Institute'".
- Source: https://www.gov.uk/government/news/tackling-ai-security-risks-to-unleash-growth-and-deliver-plan-for-change
- verified-primary

---

## 8. EU General-Purpose AI Code of Practice

| Fact | Date | Source | Confidence |
|---|---|---|---|
| *"The code was published on July 10, 2025."* It has three separately authored chapters: Transparency, Copyright, and Safety & Security. The Safety & Security chapter applies only to providers of GPAI models with systemic risk (Art. 55 AI Act). | 10 Jul 2025 | https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai | verified-primary |
| **Yes, evaluations are required.** Measure 3.2: *"Signatories will conduct at least state-of-the-art model evaluations in the modalities relevant to the systemic risk to assess the model's capabilities, propensities, affordances, and/or effects, as specified in Appendix 3."* Methods listed include "Q&A sets, task-based evaluations, benchmarks, red-teaming ..., human uplift studies". | 10 Jul 2025 | Safety and Security Chapter PDF: https://ec.europa.eu/newsroom/dae/redirection/document/118119 | verified-primary |
| **Independent external evaluation** (Appendix 3.5): *"Signatories will ensure that adequately qualified independent external evaluators conduct model evaluations"*. Exceptions: the model is "similarly safe or safer", or no qualified evaluator could be appointed after a search (e.g. a 20-business-day public call). Model Reports must include evaluation results and "at least five, random samples of inputs and outputs from each relevant model evaluation". | 10 Jul 2025 | same PDF | verified-primary |

---

## Summary of corrections to the brief

1. **FrontierMath.** The 20 Dec 2024 change was a one-line acknowledgement in arXiv v5, not a disclosure of access terms. Access terms came on 23 Jan 2025. The holdout was 50 problems, still "being finalised" then, and OpenAI receives their statements but not their solutions. The "about 10%" is from April 2025; Epoch's hub now shows up to 18.7% for o3 after November 2025 re-runs.
2. **Llama 4.** Date LMArena's statement 8 Apr 2025 UTC (7 Apr Pacific). "32nd" is not an LMArena-sourced number.
3. **SWE-bench Verified.** 59.4% covers test design and/or problem description issues, on problems o3 failed to solve consistently. OpenAI's SWE-bench Pro recommendation was retracted on 8 Jul 2026. Epoch's "Flawed" verdict is dated 3 Sep 2026.
4. **GSM1k.** 1,205 problems (final version) and "up to 8%" (final) versus 13% (v1). r² is 0.36 (final) versus 0.32 (v1). Some Llama models also overfit (final version). **GSM1k was publicly released on 31 Mar 2025.**
5. **Open LLM Leaderboard.** Retired 13 Mar 2025; "over 13K models"; reason "slowly becoming obsolete ... hill climb irrelevant directions".
6. **Papers with Code.** Sunset 24 Jul 2025, per Hugging Face staff and the Wayback timeline. There is no formal notice.
7. **US institute.** CAISI is now styled CAISSI on NIST pages (from about Oct 2026). HAL is paused. LiveBench is now "LiveBench 2.0" with private scored tasks.
