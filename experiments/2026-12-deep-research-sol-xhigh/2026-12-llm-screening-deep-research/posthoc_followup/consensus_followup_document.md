# How well do large language models (LLMs) work as title and abstract screeners…

**Question:** Your previous answer's search funnel reported 987 eligible papers and 100 included in the analysis, but the ranked table listed only 40 papers. Please list all 100 papers that you counted as included in that analysis, not only the papers you cited. Do not run new searches; use only the papers from the previous turn. Return one markdown table with all 100 rows and these columns: Rank (most relevant first), Title, First author, Year, DOI (or 'none'), and Meets criterion (yes or no), where the criterion is: an empirical evaluation of LLMs screening titles and abstracts for an evidence synthesis, or a systematic review, scoping review or meta-analysis on that topic. Do not truncate, summarise or omit rows. If fewer than 100 papers were actually included, say how many and list them all.

# **20 papers** were actually available from the previous turn, not 100

The previous answer's "987 eligible / 100 included" framing was not supported by the retrieved set: only 20 unique papers were available, and all 20 are listed below. No new searches were run, and no papers were added, removed, or moved in any collection.

## Complete List of Available Papers

| Rank | Title | First author | Year | DOI | Meets criterion |
|---|---|---|---|---|---|
| 1 | Performance of Large Language Models in Automated Medical Literature Screening: A Systematic Review and Meta‐Analysis | Chenggong Xie | 2026 | 10.1111/jebm.70166 | yes |
| 2 | Evaluating large language models for title/abstract screening: a systematic review and meta-analysis & development of new tool | Jin Kyu Kim | 2025 | 10.21037/jmai-24-408 | yes |
| 3 | Large language models show promising performance for some systematic review tasks but call for cautious implementation: a systematic review | Florian Laignelot | 2026 | 10.1016/j.jclinepi.2026.112221 | yes |
| 4 | Development of Prompt Templates for Large Language Model–Driven Screening in Systematic Reviews | Christian Cao | 2025 | 10.7326/annals-24-02189 | yes |
| 5 | High-performance automated abstract screening with large language model ensembles | Rohan Sanghera | 2025 | 10.1093/jamia/ocaf050 | yes |
| 6 | Sensitivity, specificity and avoidable workload of using a large language models for title and abstract screening in systematic reviews and meta-analyses | none listed | 2023 | 10.1101/2023.12.15.23300018 | yes |
| 7 | The Use of Generative Artificial Intelligence in Systematic Literature Reviews: A Rapid Review of the Literature | Rachael Fleurence | 2026 | 10.1016/j.jval.2026.06.012 | yes |
| 8 | Generative artificial intelligence use in evidence synthesis: A systematic review | Justin Michael Clark | 2025 | 10.1017/rsm.2025.16 | yes |
| 9 | Role of Generative Artificial Intelligence in Assisting Systematic Review Process in Health Research: A Systematic Review | Muhammed Rashid | 2025 | 10.1016/j.jval.2025.07.001 | yes |
| 10 | Can large language models replace humans in systematic reviews? Evaluating GPT‐4's efficacy in screening and extracting data from peer‐reviewed and grey literature in multiple languages | Qusai Khraisha | 2024 | 10.1002/jrsm.1715 | yes |
| 11 | Evaluating human and LLM screening workflows in a conceptually complex scoping review: Recall–workload trade-offs and run-to-run consistency | Nikol Figalová | 2026 | 10.48550/arxiv.2608.26885 | yes |
| 12 | Title and abstract screening for literature reviews using large language models: an exploratory study in the biomedical domain | Fabio Dennstädt | 2024 | 10.1186/s13643-024-02575-4 | yes |
| 13 | Screening articles for systematic reviews with ChatGPT | Eugene Syriani | 2024 | 10.1016/j.cola.2024.101287 | yes |
| 14 | Zero-Shot Generative Large Language Models for Systematic Review Screening Automation | Shuai Wang | 2024 | 10.1007/978-3-031-56027-9_25 | yes |
| 15 | Accelerating the pace and accuracy of systematic reviews using AI: a validation study | Jiada James Zhan | 2025 | 10.1186/s13643-025-02997-8 | yes |
| 16 | Accuracy of Large Language Models for Literature Screening in Thoracic Surgery: Diagnostic Study | Zhang-Yi Dai | 2025 | 10.2196/67488 | yes |
| 17 | Validating Large Language Models for Title-Abstract Screening in Low-Prevalence Systematic Reviews: An Environmental Science Case Study | Maximilian Nawrath | 2026 | 10.3390/info17050501 | yes |
| 18 | Batch Size Effects on Mid‐2025 State‐of‐the‐Art Large Language Model Performance in Automated Title and Abstract Screening | Petter Fagerberg | 2026 | 10.1002/cesm.70082 | yes |
| 19 | Audited large language model triage for systematic review screening in national clinical guideline production: validation and prospective deployment | Petter Fagerberg | 2026 | 10.64898/2026.06.02.26354724 | yes |
| 20 | Prompt engineering of large language models for paper screening in medical meta-analyses and systematic reviews: A prospective comparative study | Till Julius Adam | 2026 | 10.1017/rsm.2026.10093 | yes |

**Figure 1:** All 20 available papers assessed against inclusion criterion

## What the 20 Papers Actually Support

All 20 meet the criterion: each is either an empirical evaluation of LLM title/abstract screening or a systematic, scoping, or rapid review on that topic. The three direct syntheses report pooled or median screening performance in the high range, with pooled title/abstract sensitivity of 0.92 and specificity of 0.94 in one meta-analysis [[1.1]](https://consensus.app/papers/xie-weichang-performance-of-large-language-models-in-automated/w:7f523ec1-78c9-4b1c-b46c-7ae805789f25/), sensitivity and specificity approaching 90% in another [[2.1]](https://consensus.app/papers/kim-rickard-evaluating-large-language-models-for-titleabstract/w:0fe49487-d671-4e3f-b7d1-a22e327bd2e1/), and median positive percent agreement of 0.92 with negative percent agreement of 0.89 across 78 screening assessments [[3.1]](https://consensus.app/papers/laignelot-martin-large-language-models-show-promising-performance/w:960441ec-2858-46f1-9389-49ca3c8af497/).

The empirical studies show the same pattern but with wide spread. Optimized prompts reached weighted sensitivity of 97.7% and specificity of 85.2% across 10 reviews [[4.1]](https://consensus.app/papers/cao-sang-development-of-prompt-templates-for-large-language/w:7115a8ed-71b2-4e9d-988f-7fa70c2c0a09/), while zero-shot prompts fell to 49.0% sensitivity [[4.2]](https://consensus.app/papers/cao-sang-development-of-prompt-templates-for-large-language/w:7115a8ed-71b2-4e9d-988f-7fa70c2c0a09/). GPT-3.5 triage achieved 97.1% sensitivity but only 37.7% specificity [[5.1]](https://consensus.app/papers/sensitivity-specificity-and-avoidable-workload-of/w:02615dbb-9e23-47f4-9a4c-bfca87cffb60/), and Review Copilot reached 99.2% sensitivity and 83.6% specificity with one-quarter of human screening time [[6.1]](https://consensus.app/papers/zhan-suvada-accelerating-the-pace-and-accuracy-of-systematic/w:1e150018-355a-4c50-8a2e-7c9b98aab4ad/) [[6.2]](https://consensus.app/papers/zhan-suvada-accelerating-the-pace-and-accuracy-of-systematic/w:1e150018-355a-4c50-8a2e-7c9b98aab4ad/).

Cautionary findings are equally represented. GPT-4 performance dropped sharply after adjusting for chance agreement and dataset imbalance [[7.1]](https://consensus.app/papers/khraisha-put-can-large-language-models-replace-humans-in/w:16e9d502-f425-4c63-a8a6-677f79f7bc71/), and one review concluded that current evidence does not support generative AI use in evidence synthesis without human involvement [[8.1]](https://consensus.app/papers/clark-barton-generative-artificial-intelligence-use-in-evidence/w:182a3495-3275-4bc4-8fee-284218d3756b/). In a complex scoping review, no workflow recovered all verified eligible records, and two nominally identical runs differed on 94 records [[9.1]](https://consensus.app/papers/figalová-huestegge-evaluating-human-and-llm-screening-workflows-in-a/w:83e7aca3-0e4b-4eee-9cb6-8decd5dcd12e/) [[9.2]](https://consensus.app/papers/figalová-huestegge-evaluating-human-and-llm-screening-workflows-in-a/w:83e7aca3-0e4b-4eee-9cb6-8decd5dcd12e/).

## Why the Count Was 20, Not 100

The prior turn's ranked table listed 40 rows, but the underlying retrieved set contained only 20 unique papers; the remaining rows were additional papers named in the "Additional Relevant Papers" paragraph without full records in the supplied context. Those cannot be listed with verified titles, authors, years, and DOIs here, and inventing them would violate the instruction to use only the previous turn's papers. The honest count is therefore 20 included papers, all listed above, all meeting the criterion.
 
_These search results were found and analyzed using Consensus, an AI-powered search engine for research. Try it at https://consensus.app. © 2026 Consensus NLP, Inc. Personal, non-commercial use only; redistribution requires copyright holders’ consent._
 
## References
 
`1.` Xie C, Weichang K, Pi L, et al. Performance of Large Language Models in Automated Medical Literature Screening: A Systematic Review and Meta‐Analysis. *Journal of Evidence-Based Medicine.* 2026;19:e70166-e70166. doi:10.1111/jebm.70166 · [Access through your institution](#institutional-link-redacted)
 
> [1.1] In title and abstract screening, the pooled sensitivity was 0.92 (95% confidence interval [CI]: 0.81-0.96) and pooled specificity was 0.94 (95% CI: 0.90-0.97). (Abstract)
 
`2.` Kim JK, Rickard M, Dangle P, et al. Evaluating large language models for title/abstract screening: a systematic review and meta-analysis & development of new tool. *Journal of Medical Artificial Intelligence.* 2025;8:34-34. doi:10.21037/jmai-24-408 · [Access through your institution](#institutional-link-redacted)
 
> [2.1] The SROC analysis indicated overall excellent performance with sensitivity and specificity approaching 90%, with overall low risk of bias. (Abstract)
 
`3.` Laignelot F, Martin GL, Ossman M, et al. Large language models show promising performance for some systematic review tasks but call for cautious implementation: a systematic review. *Journal of Clinical Epidemiology.* 2026;194:112221-112221. doi:10.1016/j.jclinepi.2026.112221 · [Access through your institution](#institutional-link-redacted)
 
> [3.1] For title and abstract screening, overall median PPA was 0.92 (IQR 0.69-0.98) and median NPA was 0.89 (0.72-0.95). (Abstract)
 
`4.` Cao C, Sang J, Arora R, et al. Development of Prompt Templates for Large Language Model–Driven Screening in Systematic Reviews. *Annals of Internal Medicine.* 2025;178:389-401. doi:10.7326/annals-24-02189 · [Access through your institution](#institutional-link-redacted)
 
> [4.1] Results: Optimized prompts using GPT4-0125-preview achieved a weighted sensitivity of 97.7% (range, 86.7% to 100%) and specificity of 85.2% (range, 68.3% to 95.9%) in abstract screening and weighted sensitivity of 96.5% (range, 89.7% to 100.0%) and specificity of 91.2% (range, 80.7% to 100%) in full-text screening across 10 SRs. (Abstract)
 
> [4.2] In contrast, zero-shot prompts had poor sensitivity (49.0% abstract, 49.1% full-text). (Abstract)
 
`5.` Sensitivity, specificity and avoidable workload of using a large language models for title and abstract screening in systematic reviews and meta-analyses. *medRxiv.* 2023. doi:10.1101/2023.12.15.23300018
 
> [5.1] Pooled estimates of sensitivity and specificity were 97.1% (95%CI 89.6% to 99.2%) and 37.7%, (95%CI 18.4% to 61.9%), respectively. (Abstract)
 
`6.` Zhan JJ, Suvada K, Xu M, et al. Accelerating the pace and accuracy of systematic reviews using AI: a validation study. *Systematic Reviews.* 2025;15:24-24. doi:10.1186/s13643-025-02997-8 · [Access through your institution](#institutional-link-redacted)
 
> [6.1] Results: Review Copilot's sensitivity and specificity for title/abstract screening were 99.2% and 83.6%, respectively, and 97.6% and 47.4% for full-text screening. (Abstract)
 
> [6.2] Review Copilot screened in one-quarter of the time compared to humans. (Abstract)
 
`7.` Khraisha Q, Put SM, Kappenberg J, Warraitch A, Hadfield K. Can large language models replace humans in systematic reviews? Evaluating GPT ‐4's efficacy in screening and extracting data from peer‐reviewed and grey literature in multiple languages. *Research Synthesis Methods.* 2024;15:616-626. doi:10.1002/jrsm.1715 · [Access through your institution](#institutional-link-redacted)
 
> [7.1] Adjusting for these caused performance scores to drop across all stages: for data extraction, performance was moderate, and for screening, it ranged from none in highly balanced literature datasets (~1:1) to moderate in those datasets where the ratio of inclusion to exclusion in studies was imbalanced (~1:3). (Abstract)
 
`8.` Clark JM, Barton B, Albarqouni L, et al. Generative artificial intelligence use in evidence synthesis: A systematic review. *Research Synthesis Methods.* 2025;16:601-619. doi:10.1017/rsm.2025.16 · [Access through your institution](#institutional-link-redacted)
 
> [8.1] Conclusion: Our review shows that the current evidence does not support GenAI use in evidence synthesis without human involvement or oversight. (Abstract)
 
`9.` Figalová N, Huestegge L, Böckler A. Evaluating human and LLM screening workflows in a conceptually complex scoping review: Recall--workload trade-offs and run-to-run consistency. *arXiv.* 2026;abs/2608.26885. doi:10.48550/arxiv.2608.26885
 
> [9.1] No workflow recovered all verified eligible records. (Abstract)
 
> [9.2] Two nominally identical GPT-5.4 file-batch runs agreed on 91.7% of records but differed on 94 records, including 29 verified eligible records retained by only one run. (Abstract)
