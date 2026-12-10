<!-- Consensus report (interaction 'document' field), copied from raw/028_Consensus_get_thread.json with that file's redactions. -->

# How well do large language models (LLMs) work as title and abstract screeners…

**Question:** How well do large language models (LLMs) work as title and abstract screeners for evidence synthesis? Identify studies that empirically evaluate LLMs screening titles and abstracts for systematic reviews, scoping reviews, rapid reviews, meta-analyses or other evidence syntheses, for example by comparing LLM screening decisions with those of human reviewers or with published inclusion decisions and measuring sensitivity (recall), specificity, precision, workload or time saved, or agreement. Also identify systematic reviews, scoping reviews and meta-analyses of such evaluations. Only include papers that report empirical research on LLM title and abstract screening, or that are systematic reviews, scoping reviews or meta-analyses on this topic; exclude commentaries, editorials and narrative reviews. Include relevant studies regardless of whether results favour LLMs or human reviewers. Provide a ranked list of relevant papers, most relevant first, with titles and DOIs where available, and summarise the evidence. Aim for at least 20 relevant papers if available, and list every relevant paper you find; do not pad with irrelevant papers.

# LLM **title–abstract screening** is **promising but not replacement-ready**, with high recall often paired with variable specificity.

Large language models can screen titles and abstracts for evidence synthesis with often high recall and meaningful workload reduction, but performance varies sharply by model, prompt, dataset, prevalence, and workflow, so the current evidence supports supervised triage or second-reviewer roles rather than autonomous replacement [[1.1]](https://consensus.app/papers/laignelot-martin-large-language-models-show-promising-performance/w:960441ec-2858-46f1-9389-49ca3c8af497/) [[2.1]](https://consensus.app/papers/xie-weichang-performance-of-large-language-models-in-automated/w:7f523ec1-78c9-4b1c-b46c-7ae805789f25/) [[3.1]](https://consensus.app/papers/fleurence-qureshı-the-use-of-generative-artificial-intelligence-in/w:d630e445-f0f5-4678-b435-cd3dd5b0ec1f/) [[4.1]](https://consensus.app/papers/adam-davies-artificial-intelligence-tools-for-evidence/w:19ee07bd-1d91-4095-8d18-d64a51b2e6d6/).

## LLM Screening Performance

| Evidence Strength | Claim |
|---|---|
| Evidence strength: Strong (8/10) | **Recall is often high but not uniformly safe enough for replacement.** Across a 2026 systematic review of 63 studies, median title/abstract positive percent agreement was 0.92 and negative percent agreement 0.89 [[1.1]](https://consensus.app/papers/laignelot-martin-large-language-models-show-promising-performance/w:960441ec-2858-46f1-9389-49ca3c8af497/); an 18-study meta-analysis pooled sensitivity at 0.92 and specificity at 0.94 [[2.1]](https://consensus.app/papers/xie-weichang-performance-of-large-language-models-in-automated/w:7f523ec1-78c9-4b1c-b46c-7ae805789f25/); yet a screening-focused review noted that some studies exceeded 95% sensitivity but none consistently met the 99% threshold expected for replacing human screening [[5.1]](https://consensus.app/papers/sandner-fontana-evaluating-large-language-models-for-literature/w:57bc94c8-e9c4-4aa1-b061-7a640a984a9e/). |
| Evidence strength: Moderate (7/10) | **Workload reduction is substantial when recall-first prompting or ensembles are used.** Reported workload reductions ranged from about 50% to 99% across studies in meta-analysis [[2.2]](https://consensus.app/papers/xie-weichang-performance-of-large-language-models-in-automated/w:7f523ec1-78c9-4b1c-b46c-7ae805789f25/), 37.6% to 99.1% in large medical ensemble validation [[6.1]](https://consensus.app/papers/sanghera-thirunavukarasu-highperformance-automated-abstract-screening-with/w:0abe9438-69af-490f-b9c2-2d5f3b1ec9f1/), and 27% to 71% in selected higher-quality evaluations summarized in a rapid review [[3.2]](https://consensus.app/papers/fleurence-qureshı-the-use-of-generative-artificial-intelligence-in/w:d630e445-f0f5-4678-b435-cd3dd5b0ec1f/). |
| Evidence strength: Moderate (6/10) | **Performance is highly workflow-dependent.** Prompting with examples or chain-of-thought was associated with higher sensitivity than simpler prompting in meta-analysis [[2.3]](https://consensus.app/papers/xie-weichang-performance-of-large-language-models-in-automated/w:7f523ec1-78c9-4b1c-b46c-7ae805789f25/); optimized prompts far outperformed zero-shot prompts in a 10-review Annals study [[7.1]](https://consensus.app/papers/cao-sang-development-of-prompt-templates-for-large-language/w:7115a8ed-71b2-4e9d-988f-7fa70c2c0a09/) [[7.2]](https://consensus.app/papers/cao-sang-development-of-prompt-templates-for-large-language/w:7115a8ed-71b2-4e9d-988f-7fa70c2c0a09/); and repeated or differently configured runs can yield materially different retained sets even with the same model [[8.1]](https://consensus.app/papers/figalová-huestegge-evaluating-human-and-llm-screening-workflows-in-a/w:83e7aca3-0e4b-4eee-9cb6-8decd5dcd12e/) [[8.2]](https://consensus.app/papers/figalová-huestegge-evaluating-human-and-llm-screening-workflows-in-a/w:83e7aca3-0e4b-4eee-9cb6-8decd5dcd12e/). |

**Figure 1:** Evidence strength for core claims about LLM screening

LLM screening research moved from early feasibility studies to prompt-optimized and ensemble workflows.
- **Dec 2023**
  - 1 paper: [[9]](https://consensus.app/papers/sensitivity-specificity-and-avoidable-workload-of/w:02615dbb-9e23-47f4-9a4c-bfca87cffb60/)
- **Mar 2024**
  - 1 paper: [[10]](https://consensus.app/papers/khraisha-put-can-large-language-models-replace-humans-in/w:16e9d502-f425-4c63-a8a6-677f79f7bc71/)
- **May 2024**
  - 1 paper: [[11]](https://consensus.app/papers/tran-gartlehner-sensitivity-and-specificity-of-using-gpt35-turbo/w:79f48122-9770-4c50-86e9-aac0cd5f0775/)
- **Jun 2024**
  - 2 papers: [[12]](https://consensus.app/papers/prompting-is-all-you-need-llms-for-systematic/w:8f7f9328-b1bf-40ee-b2ea-584cdb47f3ea/) [[13]](https://consensus.app/papers/huotala-kuutila-the-promise-and-challenges-of-using-llms-to/w:e9690ab6-bcb4-486a-b640-645152251a10/)
- **Jul 2024**
  - 1 paper: [[14]](https://consensus.app/papers/oami-okada-performance-of-a-large-language-model-in-screening/w:47033d1c-20e6-4ead-b576-7d189045c4c9/)
- **Jan 2025**
  - 1 paper: [[5]](https://consensus.app/papers/sandner-fontana-evaluating-large-language-models-for-literature/w:57bc94c8-e9c4-4aa1-b061-7a640a984a9e/)
- **Feb 2025**
  - 1 paper: [[7]](https://consensus.app/papers/cao-sang-development-of-prompt-templates-for-large-language/w:7115a8ed-71b2-4e9d-988f-7fa70c2c0a09/)
- **Mar 2025**
  - 3 papers: [[6]](https://consensus.app/papers/sanghera-thirunavukarasu-highperformance-automated-abstract-screening-with/w:0abe9438-69af-490f-b9c2-2d5f3b1ec9f1/) [[15]](https://consensus.app/papers/oami-okada-gpt35-turbo-and-gpt4-turbo-in-title-and-abstract/w:41abdf84-4f2f-4a3e-8dc2-f9fb803b1696/) [[16]](https://consensus.app/papers/dai-wang-accuracy-of-large-language-models-for-literature/w:fd933b58-2032-4b9f-851e-38be837af509/)
- **Aug 2025**
  - 1 paper: [[17]](https://consensus.app/papers/ito-ikehara-is-large-language-modelassisted-citation-screening/w:fd5ff8fa-69d2-4845-bdcc-2ba001037f6b/)
- **Oct 2025**
  - 1 paper: [[18]](https://consensus.app/papers/huotala-kuutila-sesreval-dataset-for-evaluating-llms-in-the/w:441bd0b9-fa4c-4d74-b41a-a3464ab3ced9/)
- **Mar 2026**
  - 1 paper: [[1]](https://consensus.app/papers/laignelot-martin-large-language-models-show-promising-performance/w:960441ec-2858-46f1-9389-49ca3c8af497/)
- **Apr 2026**
  - 2 papers: [[19]](https://consensus.app/papers/fagerberg-sallander-batch-size-effects-on-mid‐2025-state‐of‐the‐art/w:aa444a3c-ab74-40c6-a29c-e4a7a83ab20f/) [[20]](https://consensus.app/papers/hida-ribeiro-beyond-accuracy-llm-variability-in-evidence/w:ef9e8e64-c810-499f-9751-233a22a84b98/)
- **Jul 2026**
  - 2 papers: [[2]](https://consensus.app/papers/xie-weichang-performance-of-large-language-models-in-automated/w:7f523ec1-78c9-4b1c-b46c-7ae805789f25/) [[3]](https://consensus.app/papers/fleurence-qureshı-the-use-of-generative-artificial-intelligence-in/w:d630e445-f0f5-4678-b435-cd3dd5b0ec1f/)
- **Aug 2026**
  - 1 paper: [[8]](https://consensus.app/papers/figalová-huestegge-evaluating-human-and-llm-screening-workflows-in-a/w:83e7aca3-0e4b-4eee-9cb6-8decd5dcd12e/)
- **Oct 2026**
  - 1 paper: [[4]](https://consensus.app/papers/adam-davies-artificial-intelligence-tools-for-evidence/w:19ee07bd-1d91-4095-8d18-d64a51b2e6d6/)
**Figure 2:** Timeline of empirical LLM screening evaluations

The timeline shows a clear arc from early GPT-3.5 feasibility work in 2023–2024 toward larger validations, ensembles, calibration, and prospective deployment by 2025–2026. The main shift is from asking whether LLMs can screen at all to asking which workflow reaches acceptable recall with auditable oversight.

## Empirical Performance

Early direct evaluations already showed the core trade-off: high sensitivity is achievable, but specificity and precision can collapse in low-prevalence datasets. In five systematic reviews totaling 22,665 citations, GPT-3.5 under a balanced rule reached sensitivities of 81.1% to 96.5% and specificities of 25.8% to 80.4%; under a sensitivity-optimized rule, sensitivity rose to 94.6% to 99.8% while specificity fell to 2.2% to 46.6% [[11.1]](https://consensus.app/papers/tran-gartlehner-sensitivity-and-specificity-of-using-gpt35-turbo/w:79f48122-9770-4c50-86e9-aac0cd5f0775/) [[11.2]](https://consensus.app/papers/tran-gartlehner-sensitivity-and-specificity-of-using-gpt35-turbo/w:79f48122-9770-4c50-86e9-aac0cd5f0775/). The related preprint estimated pooled sensitivity 97.1% but specificity only 37.7%, and projected 65% avoidable screening workload if used as a triage tool [[9.1]](https://consensus.app/papers/sensitivity-specificity-and-avoidable-workload-of/w:02615dbb-9e23-47f4-9a4c-bfca87cffb60/) [[9.2]](https://consensus.app/papers/sensitivity-specificity-and-avoidable-workload-of/w:02615dbb-9e23-47f4-9a4c-bfca87cffb60/).

Prospective medical validation was less optimistic when benchmarked against full review workflows. In the sepsis guideline study, GPT-4 Turbo reached integrated sensitivity 0.75 and specificity 0.99 in the primary analysis, improving to sensitivity 0.91 and specificity 0.98 after post hoc prompt changes, while reducing screening time from 17.2 to 1.3 minutes per 100 studies [[14.1]](https://consensus.app/papers/oami-okada-performance-of-a-large-language-model-in-screening/w:47033d1c-20e6-4ead-b576-7d189045c4c9/) [[14.2]](https://consensus.app/papers/oami-okada-performance-of-a-large-language-model-in-screening/w:47033d1c-20e6-4ead-b576-7d189045c4c9/) [[14.3]](https://consensus.app/papers/oami-okada-performance-of-a-large-language-model-in-screening/w:47033d1c-20e6-4ead-b576-7d189045c4c9/). A follow-up comparison found GPT-4 Turbo had much higher specificity than GPT-3.5 Turbo with similar sensitivity, though GPT-3.5 was faster [[15.1]](https://consensus.app/papers/oami-okada-gpt35-turbo-and-gpt4-turbo-in-title-and-abstract/w:41abdf84-4f2f-4a3e-8dc2-f9fb803b1696/).

Prompt optimization can transform performance. In 10 systematic reviews covering 48,425 citations, optimized GPT-4 prompts achieved weighted abstract-screening sensitivity 97.7% and specificity 85.2%, whereas zero-shot prompts had only 49.0% sensitivity [[7.1]](https://consensus.app/papers/cao-sang-development-of-prompt-templates-for-large-language/w:7115a8ed-71b2-4e9d-988f-7fa70c2c0a09/) [[7.2]](https://consensus.app/papers/cao-sang-development-of-prompt-templates-for-large-language/w:7115a8ed-71b2-4e9d-988f-7fa70c2c0a09/). That study also estimated that 10,000 citations could be screened in under a day for about $157 versus more than 83 human hours and about $1,667 for single human screening [[7.3]](https://consensus.app/papers/cao-sang-development-of-prompt-templates-for-large-language/w:7115a8ed-71b2-4e9d-988f-7fa70c2c0a09/). A related preprint describing the same prompt framework reported mean sensitivity 97.5% across ten reviews and large cost and time reductions, but that evidence should be interpreted as overlapping rather than independent [[12.1]](https://consensus.app/papers/prompting-is-all-you-need-llms-for-systematic/w:8f7f9328-b1bf-40ee-b2ea-584cdb47f3ea/) [[12.2]](https://consensus.app/papers/prompting-is-all-you-need-llms-for-systematic/w:8f7f9328-b1bf-40ee-b2ea-584cdb47f3ea/).

### Key Figures

The most informative figures show how performance depends on the operating point rather than on a single accuracy number. Together they illustrate why recall-first screening can be useful while still demanding local validation and human oversight [[7.1]](https://consensus.app/papers/cao-sang-development-of-prompt-templates-for-large-language/w:7115a8ed-71b2-4e9d-988f-7fa70c2c0a09/) [[19.1]](https://consensus.app/papers/fagerberg-sallander-batch-size-effects-on-mid‐2025-state‐of‐the‐art/w:aa444a3c-ab74-40c6-a29c-e4a7a83ab20f/) [[8.3]](https://consensus.app/papers/figalová-huestegge-evaluating-human-and-llm-screening-workflows-in-a/w:83e7aca3-0e4b-4eee-9cb6-8decd5dcd12e/).

Sensitivity and specificity of large language model (LLM)–assisted literature screening in the secondary analysis. [[16]](https://consensus.app/papers/dai-wang-accuracy-of-large-language-models-for-literature/w:fd933b58-2032-4b9f-851e-38be837af509/)

*How to read: This figure compares sensitivity and specificity estimates for LLM-assisted screening across analyses. Higher sensitivity and specificity together indicate better screening performance.*
**Figure 3:** Sensitivity and specificity across LLM screening analyses

Model performance at a matched batch size of 100 titles and abstracts per prompt. [[19]](https://consensus.app/papers/fagerberg-sallander-batch-size-effects-on-mid‐2025-state‐of‐the‐art/w:aa444a3c-ab74-40c6-a29c-e4a7a83ab20f/)

*How to read: Rows compare models at the same batch size, and columns report sensitivity and specificity. Compare across rows to see throughput trade-offs between models.*
**Figure 4:** Model performance at matched abstract batch size

Operational recall as a function of retained screening workload across human and LLM-based screening workflows. [[8]](https://consensus.app/papers/figalová-huestegge-evaluating-human-and-llm-screening-workflows-in-a/w:83e7aca3-0e4b-4eee-9cb6-8decd5dcd12e/)

*How to read: The horizontal axis shows retained workload and the vertical axis shows operational recall. Each point is one human or LLM workflow configuration.*
**Figure 5:** Recall versus workload across screening workflows

## Heterogeneity and Failure Modes

Evidence is mixed outside tightly optimized biomedical settings. In multilingual and grey-literature evaluation, GPT-4 sometimes looked human-like on raw accuracy but performance dropped after correcting for imbalance and chance agreement, with screening ranging from none to moderate depending on dataset balance [[10.1]](https://consensus.app/papers/khraisha-put-can-large-language-models-replace-humans-in/w:16e9d502-f425-4c63-a8a6-677f79f7bc71/) [[10.2]](https://consensus.app/papers/khraisha-put-can-large-language-models-replace-humans-in/w:16e9d502-f425-4c63-a8a6-677f79f7bc71/). In a thoracic-surgery diagnostic study, pooled title/abstract sensitivity was only 0.73 before post hoc prompt revision, though specificity was 0.99 and prompt revision pushed sensitivity to 0.98 [[16.1]](https://consensus.app/papers/dai-wang-accuracy-of-large-language-models-for-literature/w:fd933b58-2032-4b9f-851e-38be837af509/) [[16.2]](https://consensus.app/papers/dai-wang-accuracy-of-large-language-models-for-literature/w:fd933b58-2032-4b9f-851e-38be837af509/). In a scoping review on delirium interventions, GPT-4 Turbo sensitivity was only 0.43 against abstract-stage decisions, GPT-4o reached 0.71, and only the newer o1 model reached 1.00 sensitivity while sacrificing specificity to 0.91 [[17.1]](https://consensus.app/papers/ito-ikehara-is-large-language-modelassisted-citation-screening/w:fd5ff8fa-69d2-4845-bdcc-2ba001037f6b/).

Nonmedical and software-engineering studies are less favorable on average. In a 24-review software-engineering benchmark with 34,528 labeled studies, no LLM achieved high recall with reasonable precision, and between-review variation exceeded between-model variation [[18.1]](https://consensus.app/papers/huotala-kuutila-sesreval-dataset-for-evaluating-llms-in-the/w:441bd0b9-fa4c-4d74-b41a-a3464ab3ced9/) [[18.2]](https://consensus.app/papers/huotala-kuutila-sesreval-dataset-for-evaluating-llms-in-the/w:441bd0b9-fa4c-4d74-b41a-a3464ab3ced9/). Another software-engineering study found some LLM/prompt combinations performed as well as humans, with GPT-4 generally outperforming GPT-3.5 and few-shot prompting outperforming zero-shot prompting, but concluded that current LLMs were not significantly more accurate than human screeners overall [[13.1]](https://consensus.app/papers/huotala-kuutila-the-promise-and-challenges-of-using-llms-to/w:e9690ab6-bcb4-486a-b640-645152251a10/) [[13.2]](https://consensus.app/papers/huotala-kuutila-the-promise-and-challenges-of-using-llms-to/w:e9690ab6-bcb4-486a-b640-645152251a10/) [[13.3]](https://consensus.app/papers/huotala-kuutila-the-promise-and-challenges-of-using-llms-to/w:e9690ab6-bcb4-486a-b640-645152251a10/). Residual non-determinism, metadata dependence, and lack of consistent superiority over classical models were also reported in later software-engineering comparisons [[20.1]](https://consensus.app/papers/hida-ribeiro-beyond-accuracy-llm-variability-in-evidence/w:ef9e8e64-c810-499f-9751-233a22a84b98/) [[20.2]](https://consensus.app/papers/hida-ribeiro-beyond-accuracy-llm-variability-in-evidence/w:ef9e8e64-c810-499f-9751-233a22a84b98/).

Conceptually broad scoping reviews remain difficult. In a preregistered complex scoping review, no workflow recovered all verified eligible studies; the best human and GPT-5.4 file-batch workflows retained about 42% to 45% of records with only 82% to 83% operational recall, and nominally identical GPT-5.4 runs disagreed on 94 records including 29 eligible studies retained by only one run [[8.4]](https://consensus.app/papers/figalová-huestegge-evaluating-human-and-llm-screening-workflows-in-a/w:83e7aca3-0e4b-4eee-9cb6-8decd5dcd12e/) [[8.5]](https://consensus.app/papers/figalová-huestegge-evaluating-human-and-llm-screening-workflows-in-a/w:83e7aca3-0e4b-4eee-9cb6-8decd5dcd12e/) [[8.1]](https://consensus.app/papers/figalová-huestegge-evaluating-human-and-llm-screening-workflows-in-a/w:83e7aca3-0e4b-4eee-9cb6-8decd5dcd12e/). A separate conceptual-diffusion study likewise found that reliability depended strongly on conceptual clarity and criteria structure [[21.1]](https://consensus.app/papers/cheng-dong-large-language-models-for-literature-screening-in/w:376a2bfa-49c2-4b9e-a266-ed447144f936/) [[21.2]](https://consensus.app/papers/cheng-dong-large-language-models-for-literature-screening-in/w:376a2bfa-49c2-4b9e-a266-ed447144f936/).

## Ensembles, Calibration, and Human–AI Workflows

The strongest recent results come from conservative ensembles or calibrated human-in-the-loop pipelines rather than single-model autonomous exclusion. Across 23 Cochrane reviews and 119,695 citations, the best LLM-prompt combinations had sensitivity from 0.756 to 1.000, and 66 LLM-human or LLM-LLM ensembles achieved perfect sensitivity with workload reductions from 37.6% to 99.1%, though precision remained low in comprehensive imbalanced datasets [[6.2]](https://consensus.app/papers/sanghera-thirunavukarasu-highperformance-automated-abstract-screening-with/w:0abe9438-69af-490f-b9c2-2d5f3b1ec9f1/) [[6.1]](https://consensus.app/papers/sanghera-thirunavukarasu-highperformance-automated-abstract-screening-with/w:0abe9438-69af-490f-b9c2-2d5f3b1ec9f1/). A PNAS study of 18 LLMs across three systematic reviews concluded that any tested LLM could reduce one reviewer’s workload by 33% to 93%, but only with carefully refined inclusion and exclusion criteria [[22.1]](https://consensus.app/papers/delgadochaves-jennings-transforming-literature-screening-the-emerging/w:1f8a787c-2deb-4729-ba92-47e4fbbac1fa/) [[22.2]](https://consensus.app/papers/delgadochaves-jennings-transforming-literature-screening-the-emerging/w:1f8a787c-2deb-4729-ba92-47e4fbbac1fa/).

Recent recall-first systems are even more conservative. MechaScreener achieved perfect recall across 10 Cochrane review libraries with macro-average specificity 0.61, automatically excluding over 60% of irrelevant literature while missing none of the included studies in that benchmark [[23.1]](https://consensus.app/papers/forbes-carter-mechascreener-large-language-modelbased-automated/w:3114e703-44b6-4132-a418-8a1621e38b9c/) [[23.2]](https://consensus.app/papers/forbes-carter-mechascreener-large-language-modelbased-automated/w:3114e703-44b6-4132-a418-8a1621e38b9c/) [[23.3]](https://consensus.app/papers/forbes-carter-mechascreener-large-language-modelbased-automated/w:3114e703-44b6-4132-a418-8a1621e38b9c/). A dual-model GUI ensemble using GPT-5 Thinking and Gemini 2.5 Pro reached 99.7% sensitivity and 49.3% specificity across 16 Cochrane reviews, with substantial duplicate-run reliability and API-equivalent performance [[24.1]](https://consensus.app/papers/fagerberg-sallander-dualmodel-llm-ensemble-via-web-chat-interfaces/w:f873c2f6-a8dc-4007-9aef-26511c505ecb/) [[24.2]](https://consensus.app/papers/fagerberg-sallander-dualmodel-llm-ensemble-via-web-chat-interfaces/w:f873c2f6-a8dc-4007-9aef-26511c505ecb/) [[24.3]](https://consensus.app/papers/fagerberg-sallander-dualmodel-llm-ensemble-via-web-chat-interfaces/w:f873c2f6-a8dc-4007-9aef-26511c505ecb/). A theoretical and empirical ensemble-size study then showed that errors are highly correlated across models, so two or three well-chosen models capture most attainable benefit and larger ensembles add little over the best trio [[25.1]](https://consensus.app/papers/quiñelen-neumann-how-many-large-language-models-does-title–abstract/w:2a2c5d8f-efd6-4775-84c8-458b8a95c2b6/) [[25.2]](https://consensus.app/papers/quiñelen-neumann-how-many-large-language-models-does-title–abstract/w:2a2c5d8f-efd6-4775-84c8-458b8a95c2b6/) [[25.3]](https://consensus.app/papers/quiñelen-neumann-how-many-large-language-models-does-title–abstract/w:2a2c5d8f-efd6-4775-84c8-458b8a95c2b6/).

Prospective deployment evidence is emerging but still limited. In Swedish national guideline production, a locked Gemini-plus-GPT ensemble achieved 98.0% mean review-level sensitivity on 419 Cochrane reviews and 96.7% on external topic-matched validation, then prospectively triaged 74,679 records, placing 85.5% into an AI-excluded pool and reducing estimated first-pass effort from 415 to 34 person-days [[26.1]](https://consensus.app/papers/fagerberg-sallander-audited-large-language-model-triage-for-systematic/w:fd3945b0-c8f3-4eab-ae05-9ed76ca60981/) [[26.2]](https://consensus.app/papers/fagerberg-sallander-audited-large-language-model-triage-for-systematic/w:fd3945b0-c8f3-4eab-ae05-9ed76ca60981/). In audited samples, no final false negatives were confirmed among 600 sampled AI-excluded records, but this remains one prospective audited program rather than settled proof of universal safety [[26.3]](https://consensus.app/papers/fagerberg-sallander-audited-large-language-model-triage-for-systematic/w:fd3945b0-c8f3-4eab-ae05-9ed76ca60981/).

Other hybrid workflows also support assistive use. A PICOS-summary trial reduced screening time by about 75% and raised sensitivity from 88%–92% without summaries to 100% with summaries in 1,003 neurology records [[27.1]](https://consensus.app/papers/vallamchetla-abdelkader-do-it-faster-with-picos-generative-aiassisted/w:d7212d07-9c09-4253-99c4-e368d072be67/) [[27.2]](https://consensus.app/papers/vallamchetla-abdelkader-do-it-faster-with-picos-generative-aiassisted/w:d7212d07-9c09-4253-99c4-e368d072be67/). A Delphi-inspired expert–LLM workflow reported 96% concordance, kappa 0.91, one false exclusion, and roughly 70% manual time reduction in a 100-record audited sample [[28.1]](https://consensus.app/papers/pournik-watts-a-hybrid-delphiinspired-expert–llm-workflow-for/w:fbdb248e-f91c-4836-978b-912ad0ab4c4c/) [[28.2]](https://consensus.app/papers/pournik-watts-a-hybrid-delphiinspired-expert–llm-workflow-for/w:fbdb248e-f91c-4836-978b-912ad0ab4c4c/). In contrast, one negative study concluded that humans still need to review all abstracts because some truly included studies were not ranked highly enough by either GPT-5 or a fine-tuned system [[29.1]](https://consensus.app/papers/sung-altahsh-aiassisted-systematic-review-humans-still-need-to/w:8ad1ef35-8d18-47a9-ac5b-d96d62e1a65d/).

## Systematic Reviews and Ranked Paper List

Systematic reviews and evidence maps broadly agree that title/abstract screening is the most promising LLM use case in evidence synthesis, but they also agree that autonomous unsupervised use is not supported. The broad 2026 systematic review found median title/abstract agreement near 0.9 and better performance from newer models [[1.1]](https://consensus.app/papers/laignelot-martin-large-language-models-show-promising-performance/w:960441ec-2858-46f1-9389-49ca3c8af497/) [[1.2]](https://consensus.app/papers/laignelot-martin-large-language-models-show-promising-performance/w:960441ec-2858-46f1-9389-49ca3c8af497/). A meta-analysis of 18 studies pooled title/abstract sensitivity 0.92 and specificity 0.94, with higher sensitivity from example-based or chain-of-thought prompting [[2.1]](https://consensus.app/papers/xie-weichang-performance-of-large-language-models-in-automated/w:7f523ec1-78c9-4b1c-b46c-7ae805789f25/) [[2.3]](https://consensus.app/papers/xie-weichang-performance-of-large-language-models-in-automated/w:7f523ec1-78c9-4b1c-b46c-7ae805789f25/). A 2025 GenAI review was more cautious, reporting incorrect exclusion decisions up to 83% across broader evidence-synthesis tasks and concluding that current use requires human oversight [[30.1]](https://consensus.app/papers/clark-barton-generative-artificial-intelligence-use-in-evidence/w:182a3495-3275-4bc4-8fee-284218d3756b/) [[30.2]](https://consensus.app/papers/clark-barton-generative-artificial-intelligence-use-in-evidence/w:182a3495-3275-4bc4-8fee-284218d3756b/). A living evidence map reported median LLM recall of 88% for abstract screening and concluded that no existing tool can replace human expertise [[4.1]](https://consensus.app/papers/adam-davies-artificial-intelligence-tools-for-evidence/w:19ee07bd-1d91-4095-8d18-d64a51b2e6d6/) [[4.2]](https://consensus.app/papers/adam-davies-artificial-intelligence-tools-for-evidence/w:19ee07bd-1d91-4095-8d18-d64a51b2e6d6/).

Most relevant papers, ranked by directness, scale, and evidentiary value:

| Rank | Paper | Type | Key relevance | DOI |
|---|---|---|---|---|
| 1 | Development of Prompt Templates for Large Language Model–Driven Screening in Systematic Reviews | Empirical | 10 SRs, 48,425 citations, optimized prompts, strong metrics | 10.7326/annals-24-02189 |
| 2 | High-performance automated abstract screening with large language model ensembles | Empirical | 23 reviews, 119,695 citations, ensemble validation | 10.1093/jamia/ocaf050 |
| 3 | Sensitivity and Specificity of Using GPT-3.5 Turbo Models for Title and Abstract Screening in Systematic Reviews and Meta-analyses | Empirical | Foundational large medical validation | 10.7326/m23-3389 |
| 4 | Performance of a Large Language Model in Screening Citations | Empirical prospective | Prospective guideline screening, timed comparison | 10.1001/jamanetworkopen.2024.20496 |
| 5 | Large language models show promising performance for some systematic review tasks but call for cautious implementation: a systematic review | Systematic review | Broadest screening synthesis | 10.1016/j.jclinepi.2026.112221 |
| 6 | Performance of Large Language Models in Automated Medical Literature Screening: A Systematic Review and Meta‐Analysis | Systematic review/meta-analysis | Pooled screening sensitivity/specificity | 10.1111/jebm.70166 |
| 7 | Generative artificial intelligence use in evidence synthesis: A systematic review | Systematic review | Cautious cross-task synthesis | 10.1017/rsm.2025.16 |
| 8 | Automation of Systematic Reviews with Large Language Models | Empirical | otto-SR, large validation, 96.7% sensitivity | 10.1101/2025.06.13.25329541 |
| 9 | MechaScreener: Large language model-based automated screening for systematic reviews and research | Empirical | 10 Cochrane libraries, recall 1.00 | 10.1017/rsm.2026.10124 |
| 10 | Audited large language model triage for systematic review screening in national clinical guideline production: validation and prospective deployment | Empirical prospective | Real deployment, audited triage | 10.64898/2026.06.02.26354724 |
| 11 | Evaluating the effectiveness of large language models in abstract screening: a comparative analysis | Empirical | Multi-model comparative benchmark | 10.1186/s13643-024-02609-x |
| 12 | Accuracy of Large Language Models for Literature Screening in Thoracic Surgery: Diagnostic Study | Empirical | Direct comparison vs humans and classic tools | 10.2196/67488 |
| 13 | Can large language models replace humans in systematic reviews? Evaluating GPT-4's efficacy in screening and extracting data from peer-reviewed and grey literature in multiple languages | Empirical | Multilingual and grey literature | 10.1002/jrsm.1715 |
| 14 | Methodological insights into ChatGPT’s screening performance in systematic reviews | Empirical prospective simulation | 95% sensitivity, time and workload data | 10.1186/s12874-024-02203-8 |
| 15 | Transforming literature screening: The emerging role of large language models in systematic reviews | Empirical | 18 LLMs across 3 SRs | 10.1073/pnas.2411962122 |
| 16 | Validation of large language models (Llama 3 and ChatGPT-4o mini) for title and abstract screening in biomedical systematic reviews | Empirical | Strong specificity, weaker sensitivity | 10.1017/rsm.2025.15 |
| 17 | Utilizing Large language models to select literature for meta-analysis shows workload reduction while maintaining a similar recall level as manual curation | Empirical | Meta-analysis screening pipeline | 10.1186/s12874-025-02569-3 |
| 18 | Zero-Shot Generative Large Language Models for Systematic Review Screening Automation | Empirical benchmark | Zero-shot calibration and ensembles | 10.1007/978-3-031-56027-9_25 |
| 19 | SESR-Eval: Dataset for Evaluating LLMs in the Title-Abstract Screening of Systematic Reviews | Empirical benchmark | 24 SE reviews, important negative benchmark | 10.1109/esem64174.2025.00053 |
| 20 | The Promise and Challenges of Using LLMs to Accelerate the Screening Process of Systematic Reviews | Empirical | Human-vs-LLM and prompting in software engineering | 10.1145/3661167.3661172 |
| 21 | Human-AI collaboration to identify literature for evidence synthesis | Empirical | Scoping-review collaboration, low omission possible | 10.1016/j.crsus.2024.100132 |
| 22 | Automated title and abstract screening for scoping reviews using the GPT-4 Large Language Model | Empirical | Early scoping-review GPT-4 validation | 10.48550/arxiv.2311.07918 |
| 23 | Harnessing ChatGPT for abstract screening in health-related scoping reviews: the role of structured eligibility criteria | Empirical | Criteria formulation matters in scoping reviews | 10.1186/s12913-025-13901-4 |
| 24 | Large language models for abstract screening in systematic- and scoping reviews: A diagnostic test accuracy study | Empirical | Six LLMs, systematic and scoping tasks | 10.1101/2024.10.01.24314702 |
| 25 | Compact large language models for title and abstract screening in systematic reviews: An assessment of feasibility, accuracy, and workload reduction | Empirical | Small/local models, threshold trade-offs | 10.1017/rsm.2025.10044 |
| 26 | Batch Size Effects on Mid‐2025 State‐of‐the‐Art Large Language Model Performance in Automated Title and Abstract Screening | Empirical | Operational batch-size study | 10.1002/cesm.70082 |
| 27 | How many large language models does title–abstract screening need? Theory, two replications and an evaluation at real prevalence | Empirical/theory | Correlated-error ensemble study | 10.64898/2026.11.25.26369001 |
| 28 | REFLECTIVE-TIAB: cost-effective prompt optimization for large language model-based title and abstract screening in literature reviews | Empirical | Automated prompt optimization | 10.1080/14737167.2026.2691995 |
| 29 | Screening articles for systematic reviews with ChatGPT | Empirical | Five real SR datasets, prompt strategy study | 10.1016/j.cola.2024.101287 |
| 30 | Assessing the Ability of ChatGPT to Screen Articles for Systematic Reviews | Empirical | Early foundational software-engineering study | 10.48550/arxiv.2307.06464 |

**Figure 6:** Ranked list of the most relevant screening papers

## Bottom Line

Large language models work well enough for title and abstract screening to be useful, especially as triage tools, second reviewers, or parts of conservative human-supervised ensembles, but evidence is mixed on whether any single-model workflow is safe enough for autonomous exclusion across review types [[3.2]](https://consensus.app/papers/fleurence-qureshı-the-use-of-generative-artificial-intelligence-in/w:d630e445-f0f5-4678-b435-cd3dd5b0ec1f/) [[3.3]](https://consensus.app/papers/fleurence-qureshı-the-use-of-generative-artificial-intelligence-in/w:d630e445-f0f5-4678-b435-cd3dd5b0ec1f/) [[8.6]](https://consensus.app/papers/figalová-huestegge-evaluating-human-and-llm-screening-workflows-in-a/w:83e7aca3-0e4b-4eee-9cb6-8decd5dcd12e/) [[31.1]](https://consensus.app/papers/nawrath-merlina-validating-large-language-models-for-titleabstract/w:d94743f2-6ae0-45c9-ab23-e44d062cbaaf/). The single most important shift is that newer prompt-engineered and ensemble workflows can now approach or sometimes exceed human recall on some benchmarks while cutting workload dramatically [[7.1]](https://consensus.app/papers/cao-sang-development-of-prompt-templates-for-large-language/w:7115a8ed-71b2-4e9d-988f-7fa70c2c0a09/) [[6.1]](https://consensus.app/papers/sanghera-thirunavukarasu-highperformance-automated-abstract-screening-with/w:0abe9438-69af-490f-b9c2-2d5f3b1ec9f1/) [[26.1]](https://consensus.app/papers/fagerberg-sallander-audited-large-language-model-triage-for-systematic/w:fd3945b0-c8f3-4eab-ae05-9ed76ca60981/). The biggest open question is external validity: whether these high-recall results remain stable across conceptually difficult reviews, low-prevalence datasets, repeated runs, changing model versions, and real prospective review programs outside the benchmark settings where they were developed [[5.2]](https://consensus.app/papers/sandner-fontana-evaluating-large-language-models-for-literature/w:57bc94c8-e9c4-4aa1-b061-7a640a984a9e/) [[8.1]](https://consensus.app/papers/figalová-huestegge-evaluating-human-and-llm-screening-workflows-in-a/w:83e7aca3-0e4b-4eee-9cb6-8decd5dcd12e/) [[20.1]](https://consensus.app/papers/hida-ribeiro-beyond-accuracy-llm-variability-in-evidence/w:ef9e8e64-c810-499f-9751-233a22a84b98/).
 
_These search results were found and analyzed using Consensus, an AI-powered search engine for research. Try it at https://consensus.app. © 2026 Consensus NLP, Inc. Personal, non-commercial use only; redistribution requires copyright holders’ consent._
 
## References
 
`1.` Laignelot F, Martin GL, Ossman M, et al. Large language models show promising performance for some systematic review tasks but call for cautious implementation: a systematic review. *Journal of Clinical Epidemiology.* 2026;194:112221-112221. doi:10.1016/j.jclinepi.2026.112221 · [Access through your institution]([institutional LibKey URL removed])
 
> [1.1] For title and abstract screening, overall median PPA was 0.92 (IQR 0.69-0.98) and median NPA was 0.89 (0.72-0.95). (Abstract)
 
> [1.2] Late-generation LLMs released after GPT-4 seemed to provide higher performance than earlier models. (Abstract)
 
`2.` Xie C, Weichang K, Pi L, et al. Performance of Large Language Models in Automated Medical Literature Screening: A Systematic Review and Meta‐Analysis. *Journal of Evidence-Based Medicine.* 2026;19:e70166-e70166. doi:10.1111/jebm.70166 · [Access through your institution]([institutional link resolver URL removed])
 
> [2.1] In title and abstract screening, the pooled sensitivity was 0.92 (95% confidence interval [CI]: 0.81-0.96) and pooled specificity was 0.94 (95% CI: 0.90-0.97). (Abstract)
 
> [2.2] Several studies reported substantial efficiency gains, including workload reductions ranging from approximately 50% to 99% and screening time reductions of up to tenfold. (Abstract)
 
> [2.3] Prompt strategies incorporating examples or chain-of-thought reasoning were associated with higher sensitivity than strategies without these approaches (0.95 vs. 0.86, p < 0.01). (Abstract)
 
`3.` Fleurence R, Qureshı R, Aggarwal R, et al. The Use of Generative Artificial Intelligence in Systematic Literature Reviews: A Rapid Review of the Literature. *Value in Health.* 2026. doi:10.1016/j.jval.2026.06.012 · [Access through your institution]([institutional LibKey URL removed])
 
> [3.1] Results: Among 115 included studies, evidence supporting the use of GenAI was strongest for title/abstract screening (n = 51) and data extraction (n = 33). (Abstract)
 
> [3.2] Selected high-quality evaluations reported sensitivities ≥ 90%, workload reductions of 27% to 71%, and human-comparable or superior performance in calibrated human-in-the-loop workflows. (Abstract)
 
> [3.3] Current evidence supports targeted, task-specific adoption with transparent reporting and human oversight, rather than full automation. (Abstract)
 
`4.` Adam GP, Davies MC, Caputo EL, et al. Artificial intelligence tools for evidence synthesis in the biomedical field: A living rapid review and evidence map. *Research Synthesis Methods.* 2026. doi:10.1017/rsm.2026.10118 · [Access through your institution]([institutional LibKey URL removed])
 
> [4.1] Large language models demonstrated variable accuracy for abstract screening (median 88% recall), full-text screening (median 96% recall), and data extraction (median 63% accuracy). (Abstract)
 
> [4.2] No existing tool can currently replace human expertise. (Abstract)
 
`5.` Sandner E, Fontana L, Kothari KU, et al. Evaluating Large Language Models for Literature Screening: A Systematic Review of Sensitivity and Workload Reduction. *International Conference on Data Science, Technology and Applications (DATA).* 2025. doi:10.5220/0013562900003967
 
> [5.1] While several approaches achieve sensitivity above 95%, none consistently reach the 99% threshold required for replacing human screening. (Abstract)
 
> [5.2] However, generalizability remains uncertain due to dataset limitations and the absence of standardized benchmarking. (Abstract)
 
`6.` Sanghera R, Thirunavukarasu AJ, Khoury ME, et al. High-performance automated abstract screening with large language model ensembles. *Journal of the American Medical Informatics Association.* 2025;32:893-904. doi:10.1093/jamia/ocaf050 · [Access through your institution]([institutional LibKey URL removed])
 
> [6.1] In addition, 66 LLM-human and LLM-LLM ensembles exhibited perfect sensitivity with a maximal precision of 0.458 with the development dataset, decreasing to 0.1450 over the comprehensive dataset; but conferring workload reductions ranging between 37.55% and 99.11%. (Abstract)
 
> [6.2] When evaluated on the comprehensive dataset, the best performing LLM-prompt combinations exhibited consistent sensitivity (range 0.756-1.000) but diminished precision (range 0.004-0.096) due to class imbalance. (Abstract)
 
`7.` Cao C, Sang J, Arora R, et al. Development of Prompt Templates for Large Language Model–Driven Screening in Systematic Reviews. *Annals of Internal Medicine.* 2025;178:389-401. doi:10.7326/annals-24-02189 · [Access through your institution]([institutional link resolver URL removed])
 
> [7.1] Results: Optimized prompts using GPT4-0125-preview achieved a weighted sensitivity of 97.7% (range, 86.7% to 100%) and specificity of 85.2% (range, 68.3% to 95.9%) in abstract screening and weighted sensitivity of 96.5% (range, 89.7% to 100.0%) and specificity of 91.2% (range, 80.7% to 100%) in full-text screening across 10 SRs. (Abstract)
 
> [7.2] In contrast, zero-shot prompts had poor sensitivity (49.0% abstract, 49.1% full-text). (Abstract)
 
> [7.3] Direct screening costs for 10 000 citations differed substantially: Where single human abstract screening was estimated to require more than 83 hours and $1666.67 USD, our LLM-based approach completed screening in under 1 day for $157.02 USD. (Abstract)
 
`8.` Figalová N, Huestegge L, Böckler A. Evaluating human and LLM screening workflows in a conceptually complex scoping review: Recall--workload trade-offs and run-to-run consistency. *arXiv.* 2026;abs/2608.26885. doi:10.48550/arxiv.2608.26885
 
> [8.1] Two nominally identical GPT-5.4 file-batch runs agreed on 91.7% of records but differed on 94 records, including 29 verified eligible records retained by only one run. (Abstract)
 
> [8.2] LLM screening performance depended on the implemented workflow, not model identity alone. (Abstract)
 
> [8.3] Discussion. (Abstract)
 
> [8.4] No workflow recovered all verified eligible records. (Abstract)
 
> [8.5] The human workflows and two GPT-5.4 file-batch runs retained 42.2-45.0% of records while achieving 82.3-82.9% recall. (Abstract)
 
> [8.6] For high-recall tasks, LLMs are better suited to validated, auditable, human-supervised workflows than autonomous exclusion. (Abstract)
 
`9.` Sensitivity, specificity and avoidable workload of using a large language models for title and abstract screening in systematic reviews and meta-analyses. *medRxiv.* 2023. doi:10.1101/2023.12.15.23300018
 
> [9.1] Pooled estimates of sensitivity and specificity were 97.1% (95%CI 89.6% to 99.2%) and 37.7%, (95%CI 18.4% to 61.9%), respectively. (Abstract)
 
> [9.2] Limiting human screening to citations which were not “ruled out” by GPT models could reduce workload by 65% and save up from 106,268 to 276,053-person work hours (i.e.,66 to 172-person years of work), every year. (Abstract)
 
`10.` Khraisha Q, Put SM, Kappenberg J, Warraitch A, Hadfield K. Can large language models replace humans in systematic reviews? Evaluating GPT ‐4's efficacy in screening and extracting data from peer‐reviewed and grey literature in multiple languages. *Research Synthesis Methods.* 2024;15:616-626. doi:10.1002/jrsm.1715 · [Access through your institution]([institutional link resolver URL removed])
 
> [10.1] Although GPT-4 had accuracy on par with human performance in some tasks, results were skewed by chance agreement and dataset imbalance. (Abstract)
 
> [10.2] Adjusting for these caused performance scores to drop across all stages: for data extraction, performance was moderate, and for screening, it ranged from none in highly balanced literature datasets (~1:1) to moderate in those datasets where the ratio of inclusion to exclusion in studies was imbalanced (~1:3). (Abstract)
 
`11.` Tran V, Gartlehner G, Yaacoub SG, et al. Sensitivity and Specificity of Using GPT-3.5 Turbo Models for Title and Abstract Screening in Systematic Reviews and Meta-analyses. *Annals of Internal Medicine.* 2024;177:791-799. doi:10.7326/m23-3389 · [Access through your institution]([institutional link resolver URL removed])
 
> [11.1] Results: Under the balanced rule, sensitivities ranged from 81.1% to 96.5% and specificities ranged from 25.8% to 80.4%. (Abstract)
 
> [11.2] Under the sensitive rule, sensitivities ranged from 94.6% to 99.8% and specificities ranged from 2.2% to 46.6%. (Abstract)
 
`12.` Prompting is all you need: LLMs for systematic review screening. *medRxiv.* 2024. doi:10.1101/2024.06.01.24308323
 
> [12.1] We evaluated our prompts across ten SRs covering four common types of SR questions (i.e., prevalence, intervention benefits, diagnostic test accuracy, prognosis), achieving a mean accuracy of 93.6% (range: 83.3-99.6%) and sensitivity of 97.5% (89.7-100%) in full-text screening. (Abstract)
 
> [12.2] While traditional human screening for an SR of 7000 articles required 530 hours and $10,000 USD, our approach completed screening in one day for $430 USD. (Abstract)
 
`13.` Huotala A, Kuutila M, Ralph P, Mäntylä M. The Promise and Challenges of Using LLMs to Accelerate the Screening Process of Systematic Reviews. *International Conference on Evaluation and Assessment in Software Engineering (EASE).* 2024. doi:10.1145/3661167.3661172
 
> [13.1] Some LLM and prompt combinations perform as well as human screeners in the screening tasks. (Abstract)
 
> [13.2] Our results indicate that a more recent LLM (GPT-4) is better than its predecessor LLM (GPT-3.5). (Abstract)
 
> [13.3] Using LLMs to automate title-abstract screening seems promising, but current LLMs are not significantly more accurate than human screeners. (Abstract)
 
`14.` Oami T, Okada Y, Nakada T. Performance of a Large Language Model in Screening Citations. *JAMA Network Open.* 2024;7:e2420496-e2420496. doi:10.1001/jamanetworkopen.2024.20496 · [Access through your institution]([institutional LibKey URL removed])
 
> [14.1] In the primary analysis of 5 CQs, LLM-assisted citation screening demonstrated an integrated sensitivity of 0.75 (95% CI, 0.43 to 0.92) and specificity of 0.99 (95% CI, 0.99 to 0.99). (Abstract)
 
> [14.2] Post hoc modifications to the command prompt improved the integrated sensitivity to 0.91 (95% CI, 0.77 to 0.97) without substantially compromising specificity (0.98 [95% CI, 0.96 to 0.99]). (Abstract)
 
> [14.3] Additionally, LLM-assisted screening was associated with reduced time for processing 100 studies (1.3 minutes vs 17.2 minutes for conventional screening methods; mean difference, -15.25 minutes [95% CI, -17.70 to -12.79 minutes]). (Abstract)
 
`15.` Oami T, Okada Y, Nakada T. GPT-3.5 Turbo and GPT-4 Turbo in Title and Abstract Screening for Systematic Reviews. *JMIR Medical Informatics.* 2025;13:e64682-e64682. doi:10.2196/64682 · [Access through your institution]([institutional LibKey URL removed])
 
> [15.1] Unlabelled: This study demonstrated that while GPT-4 Turbo had superior specificity when compared to GPT-3.5 Turbo (0.98 vs 0.51), as well as comparable sensitivity (0.85 vs 0.83), GPT-3.5 Turbo processed 100 studies faster (0.9 min vs 1.6 min) in citation screening for systematic reviews, suggesting that GPT-4 Turbo may be more suitable due to its higher specificity and highlighting the potential of large language models in optimizing literature selection. (Abstract)
 
`16.` Dai Z, Wang F, Shen C, et al. Accuracy of Large Language Models for Literature Screening in Thoracic Surgery: Diagnostic Study. *Journal of Medical Internet Research.* 2025;27:e67488-e67488. doi:10.2196/67488 · [Access through your institution]([institutional LibKey URL removed])
 
> [16.1] Title and abstract screening achieved a pooled sensitivity of 0.73 (95% CI 0.57-0.85) and specificity of 0.99 (95% CI 0.97-0.99), with an AUC of 0.97 (95% CI 0.96-0.99). (Abstract)
 
> [16.2] Post hoc revisions improved sensitivity to 0.98 (95% CI 0.74-1.00) while maintaining high specificity (0.98, 95% CI 0.94-0.99). (Abstract)
 
`17.` Ito Y, Ikehara H, Okamoto Y, Kako J. Is Large Language Model-Assisted Citation Screening Feasible in a Scoping Review on Nonpharmacological Interventions for Delirium in Patients With Cancer?. *Cureus.* 2025;17:e90026-e90026. doi:10.7759/cureus.90026
 
> [17.1] The sensitivity and specificity were 0.43 (95% CI, 0.06-0.80) and 0.99 (95% CI, 0.99-1.00) for GPT-4 Turbo, 0.71 (95% CI, 0.38-1.00) and 0.97 (95% CI, 0.96-0.98) for GPT-4o, and 1.00 (95% CI, 1.00-1.00) and 0.91 (95% CI, 0.89-0.92) for o1, respectively. (Abstract)
 
`18.` Huotala A, Kuutila M, Mäntylä M. SESR-Eval: Dataset for Evaluating LLMs in the Title-Abstract Screening of Systematic Reviews. *Proceedings of the ... ACM-IEEE International Symposium on Empirical Software Engineering and Measurement/International Symposium on Empirical Software Engineering and Measurement.* 2025. doi:10.1109/esem64174.2025.00053
 
> [18.1] Most LLMs performed similarly and the differences in screening accuracy between secondary studies are greater than differences between LLMs. (Body)
 
> [18.2] At present, LLMs are not yet recommended for automating the title-abstract screening process, since accuracy varies widely across secondary studies, and no LLM managed a high recall with reasonable precision. (Body)
 
`19.` Fagerberg P, Sallander O, Patil KV, et al. Batch Size Effects on Mid‐2025 State‐of‐the‐Art Large Language Model Performance in Automated Title and Abstract Screening. *Cochrane Evidence Synthesis and Methods.* 2026;4:e70082-e70082. doi:10.1002/cesm.70082 · [Access through your institution]([institutional LibKey URL removed])
 
> [19.1] At a practical batch size of 100, Gemini 2.5 Pro achieved the highest sensitivity (1.00, 95% CI 1.00-1.00), whereas GPT-5 delivered the highest specificity (0.98, 95% CI 0.98-0.98). (Abstract)
 
`20.` Hida GS, Ribeiro DM, Yahata E. Beyond Accuracy: LLM Variability in Evidence Screening for Software Engineering SLRs. *arXiv.* 2026;abs/2604.27006. doi:10.48550/arxiv.2604.27006
 
> [20.1] Results: LLMs exhibited substantial heterogeneity and residual non-determinism even at temperature zero. (Abstract)
 
> [20.2] Compared to classical models, performance differences were not consistent enough to support generalizable LLM superiority. (Abstract)
 
`21.` Cheng N, Dong H, Han X, Tan B, Zhu S. Large language models for literature screening in conceptually complex and interdisciplinary reviews. *Aslib Journal of Information Management.* 2026. doi:10.1108/ajim-06-2025-0363 · [Access through your institution]([institutional link resolver URL removed])
 
> [21.1] Findings: Model performance varied substantially across datasets and models. (Abstract)
 
> [21.2] These findings suggest that current LLMs can support literature screening, but their reliability depends strongly on the conceptual clarity of the review task and the structure of eligibility criteria. (Abstract)
 
`22.` Delgado-Chaves FM, Jennings MJ, Atalaia A, et al. Transforming literature screening: The emerging role of large language models in systematic reviews. *Proceedings of the National Academy of Sciences.* 2025;122:e2411962122-e2411962122. doi:10.1073/pnas.2411962122 · [Access through your institution]([institutional LibKey URL removed])
 
> [22.1] In conclusion, LLMs can reduce one reviewer's workload between 33% and 93% during title and abstract screening. (Body)
 
> [22.2] However, the exact formulation of the inclusion and exclusion criteria should be refined beforehand for ideal support of the LLMs. (Body)
 
`23.` Forbes C, Carter M, Hudson C, Glasziou P, Clark JM. MechaScreener: Large language model-based automated screening for systematic reviews and research. *Research Synthesis Methods.* 2026. doi:10.1017/rsm.2026.10124 · [Access through your institution]([institutional LibKey URL removed])
 
> [23.1] In the evaluation dataset, MechaScreener achieved a perfect recall of 1.00 (100%) in all 10 reviews, ensuring that no relevant articles were missed (pooled record-level 95% CI: 0.98-1.00). (Abstract)
 
> [23.2] Concurrently, it achieved an overall macro-average specificity of 0.61 (61%, cluster bootstrap 95% CI: 0.46-0.75; pooled record-level specificity 0.59, 95% CI: 0.59-0.60). (Abstract)
 
> [23.3] By safely eliminating over 60% of irrelevant literature during the initial screening phase without compromising recall, MechaScreener functions as a highly reliable but low-effort 'first-pass' filter, allowing researchers to substantially reduce manual workloads and reallocate resources towards full-text review and data extraction. (Abstract)
 
`24.` Fagerberg P, Sallander O, Patil KV, et al. Dual-Model LLM Ensemble via Web Chat Interfaces Reaches Near-Perfect Sensitivity for Systematic-Review Screening: A Multi-Domain Validation with Equivalence to API Access. *medRxiv.* 2025. doi:10.1101/2025.11.03.25339455
 
> [24.1] Results: The GUI-based ensemble achieved 99.7% sensitivity (95% CI, 98.3%-100.0%) and 49.3% specificity (95% CI, 44.3%-54.2%). (Abstract)
 
> [24.2] The API-based workflow yielded comparable performance, with 99.1% sensitivity (95% CI, 97.4%-99.8%) and 49.3% specificity (95% CI, 44.3%-54.2%). (Abstract)
 
> [24.3] Duplicate-run reliability was substantial to almost perfect (Cohen’s κ: 0.78-0.93). (Abstract)
 
`25.` Quiñelen E, Neumann I, Contreras M. How many large language models does title–abstract screening need? Theory, two replications and an evaluation at real prevalence. *medRxiv.* 2026. doi:10.64898/2026.11.25.26369001
 
> [25.1] Results: Errors on relevant records were correlated (intraclass correlation 0.56 among eight different models; 0.75–0.78 among roles or copies of one model): eight models carried the information of about 1.6 independent ones. (Abstract)
 
> [25.2] Three or fewer models captured 95% of the attainable gain in at least 86%, 88% and 80.8% of bootstrap replicates of every scenario in the derivation set and the two replications, respectively. (Abstract)
 
> [25.3] Conclusion: Because LLM errors are correlated, our results suggest two or three well-chosen models may suffice, but this needs deeper exploration in future studies. (Abstract)
 
`26.` Fagerberg P, Sallander O, Patil KV, et al. Audited large language model triage for systematic review screening in national clinical guideline production: validation and prospective deployment. *medRxiv.* 2026. doi:10.64898/2026.06.02.26354724
 
> [26.1] On the 419-review selection benchmark, the selected Gemini-3-flash plus GPT-5.1 ensemble achieved 98.0% (95% CI, 97.3–98.7) mean review-level sensitivity, while topic-matched validation yielded 96.7% sensitivity (95% CI, 93.7–98.9). (Abstract)
 
> [26.2] Prospective deployment screened 74,679 records, placed 63,858 (85.5%) in the AI-excluded pool and reduced estimated first-pass screening effort from 415 to 34 person-days. (Abstract)
 
> [26.3] Across 600 randomly sampled AI-excluded records from the migraine and dementia programmes, none was confirmed as a final false negative after post-unblinding adjudication; across the completed 680-record audit, all 38 final retained records had been AI flagged, whereas locked blinded human consensus missed seven. (Abstract)
 
`27.` Vallamchetla SK, Abdelkader O, Elnaggar A, et al. Do it faster with PICOS: Generative AI-Assisted systematic review screening. *Journal of Biomedical Informatics.* 2025;168:104860-104860. doi:10.1016/j.jbi.2025.104860 · [Access through your institution]([institutional LibKey URL removed])
 
> [27.1] Results: PICOS-assisted reviewers screened significantly faster (A1: 116 min; B1: 90 min) than those without (A2: 463 min; B2: 370 min), with approximately 75% reduction in screening workload. (Abstract)
 
> [27.2] Sensitivity was perfect for PICOS-assisted reviewers (100%), whereas it was lower for those without assistance (88.0% and 92.0%). (Abstract)
 
`28.` Pournik O, Watts E, Richards E, et al. A Hybrid Delphi-Inspired Expert–LLM Workflow for Efficient Evidence Screening in Systematic Reviews. *Studies in health technology and informatics.* 2026;336:670-674. doi:10.3233/shti260255
 
> [28.1] A random sample of 100 records was independently reviewed by human assessors to evaluate performance. (Abstract)
 
> [28.2] The workflow achieved 96% concordance (κ = 0.91) with human reviewers, with only one false exclusion, and reduced manual screening time by approximately 70%. (Abstract)
 
`29.` Sung H, Altahsh D, Garrison S. AI-Assisted Systematic Review: Humans Still Need to Review All Abstracts for Inclusion. *JMIR Formative Research.* 2026;10:e82896-e82896. doi:10.2196/82896 · [Access through your institution]([institutional LibKey URL removed])
 
> [29.1] Unlabelled: Although a general purpose (GPT-5), and a fine-tuned (ASReviewLab) artificial intelligence were able to rank abstracts for likely inclusion in a variety of Cochrane systematic reviews, some actually included studies were not highly ranked, necessitating human review of all abstracts. (Abstract)
 
`30.` Clark JM, Barton B, Albarqouni L, et al. Generative artificial intelligence use in evidence synthesis: A systematic review. *Research Synthesis Methods.* 2025;16:601-619. doi:10.1017/rsm.2025.16 · [Access through your institution]([institutional LibKey URL removed])
 
> [30.1] When used for (1) searching GenAI missed 68% to 96% (median = 91%) of studies, (2) screening made incorrect inclusion decisions ranging from 0% to 29% (median = 10%); and incorrect exclusion decisions ranging from 1% to 83% (median = 28%), (3) incorrect data extractions ranging from 4% to 31% (median = 14%), (4) incorrect risk-of-bias assessments ranging from 10% to 56% (median = 27%). (Abstract)
 
> [30.2] Conclusion: Our review shows that the current evidence does not support GenAI use in evidence synthesis without human involvement or oversight. (Abstract)
 
`31.` Nawrath M, Merlina A, Knight J, Welch SA, Rashidian M, Seifert-Dähnn I. Validating Large Language Models for Title-Abstract Screening in Low-Prevalence Systematic Reviews: An Environmental Science Case Study. *Information.* 2026;17:501. doi:10.3390/info17050501 · [Access through your institution]([institutional LibKey URL removed])
 
> [31.1] LLMs may meaningfully support title-abstract screening as decision-support tools, provided that human oversight is maintained and validation is transparent and reproducible. (Abstract)
