# How well do large language models (LLMs) work as title and abstract screeners…

**Question:** How well do large language models (LLMs) work as title and abstract screeners for evidence synthesis? Identify studies that empirically evaluate LLMs screening titles and abstracts for systematic reviews, scoping reviews, rapid reviews, meta-analyses or other evidence syntheses, for example by comparing LLM screening decisions with those of human reviewers or with published inclusion decisions and measuring sensitivity (recall), specificity, precision, workload or time saved, or agreement. Also identify systematic reviews, scoping reviews and meta-analyses of such evaluations. Only include papers that report empirical research on LLM title and abstract screening, or that are systematic reviews, scoping reviews or meta-analyses on this topic; exclude commentaries, editorials and narrative reviews. Include relevant studies regardless of whether results favour LLMs or human reviewers. Provide a ranked list of relevant papers, most relevant first, with titles and DOIs where available, and summarise the evidence. Aim for at least 20 relevant papers if available, and list every relevant paper you find; do not pad with irrelevant papers.

# **LLMs** usually achieve **high recall** for title/abstract screening, but reliability varies enough that **human oversight remains necessary**.

Large language models work reasonably well as title and abstract screeners for evidence synthesis when used as high-recall assistants or triage tools, but they are not yet consistently reliable enough to replace human reviewers across review topics and workflows.

## Large Language Model Screening Performance

| Evidence Strength | Claim |
|---|---|
| Evidence strength: Strong (8/10) | In systematic reviews and meta-analyses of medical screening studies, pooled title/abstract screening performance is often high, with pooled sensitivity around 0.92 and specificity around 0.90 to 0.94, but these summaries are heterogeneous and should not be treated as universal across all review types [[1.1]](https://consensus.app/papers/xie-weichang-performance-of-large-language-models-in-automated/w:7f523ec1-78c9-4b1c-b46c-7ae805789f25/) [[2.1]](https://consensus.app/papers/kim-rickard-evaluating-large-language-models-for-titleabstract/w:0fe49487-d671-4e3f-b7d1-a22e327bd2e1/) [[3.1]](https://consensus.app/papers/laignelot-martin-large-language-models-show-promising-performance/w:960441ec-2858-46f1-9389-49ca3c8af497/) |
| Evidence strength: Strong (8/10) | Across empirical evaluations, LLMs often achieve high recall with substantial workload reduction, but precision and specificity vary widely by corpus, prompt, and workflow [[4.1]](https://consensus.app/papers/cao-sang-development-of-prompt-templates-for-large-language/w:7115a8ed-71b2-4e9d-988f-7fa70c2c0a09/) [[5.1]](https://consensus.app/papers/sanghera-thirunavukarasu-highperformance-automated-abstract-screening-with/w:0abe9438-69af-490f-b9c2-2d5f3b1ec9f1/) [[6.1]](https://consensus.app/papers/sensitivity-specificity-and-avoidable-workload-of/w:02615dbb-9e23-47f4-9a4c-bfca87cffb60/) [[7.1]](https://consensus.app/papers/fleurence-qureshı-the-use-of-generative-artificial-intelligence-in/w:d630e445-f0f5-4678-b435-cd3dd5b0ec1f/) |
| Evidence strength: Moderate (6/10) | Evidence does not support fully autonomous title/abstract screening without validation and oversight, because some studies report much lower sensitivity or unstable performance in harder, low-prevalence, or conceptually complex reviews [[8.1]](https://consensus.app/papers/clark-barton-generative-artificial-intelligence-use-in-evidence/w:182a3495-3275-4bc4-8fee-284218d3756b/) [[9.1]](https://consensus.app/papers/rashid-yi-role-of-generative-artificial-intelligence-in/w:ed837e5b-7d8d-42a6-85ec-3bfb4ca390e4/) [[10.1]](https://consensus.app/papers/khraisha-put-can-large-language-models-replace-humans-in/w:16e9d502-f425-4c63-a8a6-677f79f7bc71/) [[11.1]](https://consensus.app/papers/figalová-huestegge-evaluating-human-and-llm-screening-workflows-in-a/w:83e7aca3-0e4b-4eee-9cb6-8decd5dcd12e/) |

This timeline tracks how LLM title-and-abstract screening studies progressed from early feasibility to prospective deployment.

- **Dec 2023**
  - 1 paper: [[6]](https://consensus.app/papers/sensitivity-specificity-and-avoidable-workload-of/w:02615dbb-9e23-47f4-9a4c-bfca87cffb60/)
- **Mar 2024**
  - 2 papers: [[10]](https://consensus.app/papers/khraisha-put-can-large-language-models-replace-humans-in/w:16e9d502-f425-4c63-a8a6-677f79f7bc71/) [[12]](https://consensus.app/papers/wang-scells-zeroshot-generative-large-language-models-for/w:3de1093b-57a7-4d2d-98e8-02949e02b88a/)
- **Jun 2024**
  - 1 paper: [[13]](https://consensus.app/papers/dennstädt-zink-title-and-abstract-screening-for-literature/w:44c0479a-d073-476f-9bf2-a9cacbf7c367/)
- **Jul 2024**
  - 1 paper: [[14]](https://consensus.app/papers/syriani-dávid-screening-articles-for-systematic-reviews-with/w:9dcb6382-97fe-4b8f-9470-3dd79fbb7dcd/)
- **Feb 2025**
  - 1 paper: [[4]](https://consensus.app/papers/cao-sang-development-of-prompt-templates-for-large-language/w:7115a8ed-71b2-4e9d-988f-7fa70c2c0a09/)
- **Mar 2025**
  - 2 papers: [[5]](https://consensus.app/papers/sanghera-thirunavukarasu-highperformance-automated-abstract-screening-with/w:0abe9438-69af-490f-b9c2-2d5f3b1ec9f1/) [[15]](https://consensus.app/papers/dai-wang-accuracy-of-large-language-models-for-literature/w:fd933b58-2032-4b9f-851e-38be837af509/)
- **Apr 2025**
  - 1 paper: [[8]](https://consensus.app/papers/clark-barton-generative-artificial-intelligence-use-in-evidence/w:182a3495-3275-4bc4-8fee-284218d3756b/)
- **Aug 2025**
  - 1 paper: [[9]](https://consensus.app/papers/rashid-yi-role-of-generative-artificial-intelligence-in/w:ed837e5b-7d8d-42a6-85ec-3bfb4ca390e4/)
- **Dec 2025**
  - 2 papers: [[2]](https://consensus.app/papers/kim-rickard-evaluating-large-language-models-for-titleabstract/w:0fe49487-d671-4e3f-b7d1-a22e327bd2e1/) [[16]](https://consensus.app/papers/zhan-suvada-accelerating-the-pace-and-accuracy-of-systematic/w:1e150018-355a-4c50-8a2e-7c9b98aab4ad/)
- **Mar 2026**
  - 1 paper: [[3]](https://consensus.app/papers/laignelot-martin-large-language-models-show-promising-performance/w:960441ec-2858-46f1-9389-49ca3c8af497/)
- **Apr 2026**
  - 2 papers: [[17]](https://consensus.app/papers/fagerberg-sallander-batch-size-effects-on-mid‐2025-state‐of‐the‐art/w:aa444a3c-ab74-40c6-a29c-e4a7a83ab20f/) [[18]](https://consensus.app/papers/adam-abosabie-prompt-engineering-of-large-language-models-for/w:c5412bd5-33e0-498c-a5c0-49f7c4425352/)
- **May 2026**
  - 1 paper: [[19]](https://consensus.app/papers/nawrath-merlina-validating-large-language-models-for-titleabstract/w:d94743f2-6ae0-45c9-ab23-e44d062cbaaf/)
- **Jun 2026**
  - 1 paper: [[20]](https://consensus.app/papers/fagerberg-sallander-audited-large-language-model-triage-for-systematic/w:fd3945b0-c8f3-4eab-ae05-9ed76ca60981/)
- **Jul 2026**
  - 2 papers: [[1]](https://consensus.app/papers/xie-weichang-performance-of-large-language-models-in-automated/w:7f523ec1-78c9-4b1c-b46c-7ae805789f25/) [[7]](https://consensus.app/papers/fleurence-qureshı-the-use-of-generative-artificial-intelligence-in/w:d630e445-f0f5-4678-b435-cd3dd5b0ec1f/)
- **Aug 2026**
  - 1 paper: [[11]](https://consensus.app/papers/figalová-huestegge-evaluating-human-and-llm-screening-workflows-in-a/w:83e7aca3-0e4b-4eee-9cb6-8decd5dcd12e/)
**Figure 1:** Research timeline of LLM screening evaluations

The arc runs from 2023 proof-of-concept studies, to 2024–2025 prompt and benchmarking work, to 2025–2026 prospective, ensemble, and workflow-level evaluations. The main shift is from asking whether LLMs can screen at all to asking under what safeguards, prompts, and deployment settings they can screen safely.

## 2023–2024 Feasibility

Early studies established that zero-shot and prompted LLM screening was feasible, but usually with a recall-specificity trade-off rather than uniformly strong performance. GPT-3.5 screening across five systematic reviews reached pooled sensitivity 97.1% but specificity only 37.7%, suggesting practical value as a rule-out triage tool rather than a replacement screener [[6.1]](https://consensus.app/papers/sensitivity-specificity-and-avoidable-workload-of/w:02615dbb-9e23-47f4-9a4c-bfca87cffb60/) [[6.2]](https://consensus.app/papers/sensitivity-specificity-and-avoidable-workload-of/w:02615dbb-9e23-47f4-9a4c-bfca87cffb60/). Open-source biomedical-domain experiments also found very high sensitivities, often above 94%, paired with low or highly variable specificity across ten published datasets and a prospective hypothetical review [[13.1]](https://consensus.app/papers/dennstädt-zink-title-and-abstract-screening-for-literature/w:44c0479a-d073-476f-9bf2-a9cacbf7c367/) [[13.2]](https://consensus.app/papers/dennstädt-zink-title-and-abstract-screening-for-literature/w:44c0479a-d073-476f-9bf2-a9cacbf7c367/).

Software-engineering evaluations showed similar promise with strong dependence on prompting and dataset choice. ChatGPT reached up to 82% accuracy across five real SR datasets, and prompts specifying exclusion criteria performed best [[14.1]](https://consensus.app/papers/syriani-dávid-screening-articles-for-systematic-reviews-with/w:9dcb6382-97fe-4b8f-9470-3dd79fbb7dcd/) [[14.2]](https://consensus.app/papers/syriani-dávid-screening-articles-for-systematic-reviews-with/w:9dcb6382-97fe-4b8f-9470-3dd79fbb7dcd/) [[14.3]](https://consensus.app/papers/syriani-dávid-screening-articles-for-systematic-reviews-with/w:9dcb6382-97fe-4b8f-9470-3dd79fbb7dcd/). Zero-shot benchmarking across five standard test collections found that instruction fine-tuning, calibration to target recall, and ensembles could make screening more practical and save substantial screening time versus earlier methods [[12.1]](https://consensus.app/papers/wang-scells-zeroshot-generative-large-language-models-for/w:3de1093b-57a7-4d2d-98e8-02949e02b88a/) [[12.2]](https://consensus.app/papers/wang-scells-zeroshot-generative-large-language-models-for/w:3de1093b-57a7-4d2d-98e8-02949e02b88a/) [[12.3]](https://consensus.app/papers/wang-scells-zeroshot-generative-large-language-models-for/w:3de1093b-57a7-4d2d-98e8-02949e02b88a/).

## 2025 Benchmarking

By 2025, studies became larger and more comparative. Across 10 systematic reviews and 48,425 citations, optimized generic prompts with GPT-4-class models reached weighted abstract-screening sensitivity 97.7% and specificity 85.2%, whereas zero-shot prompts had poor sensitivity near 49% [[4.1]](https://consensus.app/papers/cao-sang-development-of-prompt-templates-for-large-language/w:7115a8ed-71b2-4e9d-988f-7fa70c2c0a09/) [[4.2]](https://consensus.app/papers/cao-sang-development-of-prompt-templates-for-large-language/w:7115a8ed-71b2-4e9d-988f-7fa70c2c0a09/). In 23 Cochrane reviews and 119,695 citations, the best LLM-prompt combinations showed sensitivity from 0.756 to 1.000, and LLM-human or LLM-LLM ensembles achieved perfect sensitivity on the development set with workload reductions from 37.6% to 99.1%, although precision fell sharply in imbalanced validation data [[5.2]](https://consensus.app/papers/sanghera-thirunavukarasu-highperformance-automated-abstract-screening-with/w:0abe9438-69af-490f-b9c2-2d5f3b1ec9f1/) [[5.1]](https://consensus.app/papers/sanghera-thirunavukarasu-highperformance-automated-abstract-screening-with/w:0abe9438-69af-490f-b9c2-2d5f3b1ec9f1/).

Other 2025 studies reinforced that performance is highly workflow-dependent. Review Copilot, using GPT-4 on four published reviews, reported 99.2% sensitivity and 83.6% specificity for title/abstract screening, with 95.4% average agreement between runs and one-quarter of human screening time [[16.1]](https://consensus.app/papers/zhan-suvada-accelerating-the-pace-and-accuracy-of-systematic/w:1e150018-355a-4c50-8a2e-7c9b98aab4ad/) [[16.2]](https://consensus.app/papers/zhan-suvada-accelerating-the-pace-and-accuracy-of-systematic/w:1e150018-355a-4c50-8a2e-7c9b98aab4ad/) [[16.3]](https://consensus.app/papers/zhan-suvada-accelerating-the-pace-and-accuracy-of-systematic/w:1e150018-355a-4c50-8a2e-7c9b98aab4ad/). A thoracic-surgery diagnostic study found title/abstract pooled sensitivity of only 0.73 before prompt revision, rising to 0.98 after post hoc revision while maintaining high specificity, and outperforming ASReview and Abstrackr on sensitivity and AUC [[15.1]](https://consensus.app/papers/dai-wang-accuracy-of-large-language-models-for-literature/w:fd933b58-2032-4b9f-851e-38be837af509/) [[15.2]](https://consensus.app/papers/dai-wang-accuracy-of-large-language-models-for-literature/w:fd933b58-2032-4b9f-851e-38be837af509/) [[15.3]](https://consensus.app/papers/dai-wang-accuracy-of-large-language-models-for-literature/w:fd933b58-2032-4b9f-851e-38be837af509/) [[15.4]](https://consensus.app/papers/dai-wang-accuracy-of-large-language-models-for-literature/w:fd933b58-2032-4b9f-851e-38be837af509/).

### Key Figures

These figures matter because they show the two recurring patterns in the literature: strong potential for high-recall screening with optimized prompting, and wide between-review variation that makes local validation essential [[4.1]](https://consensus.app/papers/cao-sang-development-of-prompt-templates-for-large-language/w:7115a8ed-71b2-4e9d-988f-7fa70c2c0a09/) [[5.3]](https://consensus.app/papers/sanghera-thirunavukarasu-highperformance-automated-abstract-screening-with/w:0abe9438-69af-490f-b9c2-2d5f3b1ec9f1/) [[19.1]](https://consensus.app/papers/nawrath-merlina-validating-large-language-models-for-titleabstract/w:d94743f2-6ae0-45c9-ab23-e44d062cbaaf/). Together they illustrate why the field has shifted toward calibrated, audited, and workflow-specific deployment rather than simple one-model automation.

Receiver operating characteristics (ROC) curves of the LLM-based title and abstract screening for the different models on the CDSS\&#95;RO data set [[13]](https://consensus.app/papers/dennstädt-zink-title-and-abstract-screening-for-literature/w:44c0479a-d073-476f-9bf2-a9cacbf7c367/)

*How to read: The curves compare multiple open models on one biomedical screening dataset. The x-axis is false positive rate and the y-axis is true positive rate; curves closer to the upper left indicate better screening trade-offs.*
**Figure 2:** ROC curves for biomedical LLM screening models

Model performance at a matched batch size of 100 titles and abstracts per prompt. [[17]](https://consensus.app/papers/fagerberg-sallander-batch-size-effects-on-mid‐2025-state‐of‐the‐art/w:aa444a3c-ab74-40c6-a29c-e4a7a83ab20f/)

*How to read: The table compares several contemporary models at the same batch size. Read across rows to compare sensitivity and specificity under one operational setup.*
**Figure 3:** Batch-size matched performance of contemporary screening models

## 2025–2026 Prospective Use

The strongest recent evidence comes from larger prospective or near-prospective deployments. In Sweden’s national guideline production, a locked Gemini-3-flash plus GPT-5.1 ensemble achieved 98.0% mean review-level sensitivity on 419 reviews, 96.7% in topic-matched external validation, and prospectively screened 74,679 records while reducing estimated first-pass effort from 415 to 34 person-days [[20.1]](https://consensus.app/papers/fagerberg-sallander-audited-large-language-model-triage-for-systematic/w:fd3945b0-c8f3-4eab-ae05-9ed76ca60981/) [[20.2]](https://consensus.app/papers/fagerberg-sallander-audited-large-language-model-triage-for-systematic/w:fd3945b0-c8f3-4eab-ae05-9ed76ca60981/). In audited samples of AI-excluded records, none were confirmed as final false negatives after adjudication, though this was based on sampled audits rather than exhaustive proof of zero misses [[20.3]](https://consensus.app/papers/fagerberg-sallander-audited-large-language-model-triage-for-systematic/w:fd3945b0-c8f3-4eab-ae05-9ed76ca60981/).

Other prospective-style studies are promising but less definitive. A prospective comparative prompt-engineering study across four medical reviews and 12,360 runs found average sensitivity 83.6% and precision 18.5%, with top prompts reducing screening demands by 34.5% to 37.5% while saving 8.4 to 8.8 weeks of work [[18.1]](https://consensus.app/papers/adam-abosabie-prompt-engineering-of-large-language-models-for/w:c5412bd5-33e0-498c-a5c0-49f7c4425352/) [[18.2]](https://consensus.app/papers/adam-abosabie-prompt-engineering-of-large-language-models-for/w:c5412bd5-33e0-498c-a5c0-49f7c4425352/). A hybrid scoping-review workflow on 51,281 records reported 96% manual-burden reduction with estimated sensitivity 89.9% and specificity 96.4% [[21.1]](https://consensus.app/papers/mead-rajit-overcoming-high-volume-and-complexity-developing-a/w:76821eab-847b-4cb8-9934-e694260b13e4/) [[21.2]](https://consensus.app/papers/mead-rajit-overcoming-high-volume-and-complexity-developing-a/w:76821eab-847b-4cb8-9934-e694260b13e4/). In a conceptually complex scoping review, no workflow recovered all verified eligible records; the best LLM workflows achieved recall only around 82% to 84%, and nominally identical repeat runs differed on 94 records, including 29 verified eligible records retained by only one run [[11.2]](https://consensus.app/papers/figalová-huestegge-evaluating-human-and-llm-screening-workflows-in-a/w:83e7aca3-0e4b-4eee-9cb6-8decd5dcd12e/) [[11.3]](https://consensus.app/papers/figalová-huestegge-evaluating-human-and-llm-screening-workflows-in-a/w:83e7aca3-0e4b-4eee-9cb6-8decd5dcd12e/) [[11.4]](https://consensus.app/papers/figalová-huestegge-evaluating-human-and-llm-screening-workflows-in-a/w:83e7aca3-0e4b-4eee-9cb6-8decd5dcd12e/).

## Sources of Variation

Prompting strategy is one of the clearest determinants of performance. Optimized prompts, examples, and chain-of-thought-style reasoning improve sensitivity over simpler prompts in meta-analysis and benchmarking studies [[1.2]](https://consensus.app/papers/xie-weichang-performance-of-large-language-models-in-automated/w:7f523ec1-78c9-4b1c-b46c-7ae805789f25/) [[4.1]](https://consensus.app/papers/cao-sang-development-of-prompt-templates-for-large-language/w:7115a8ed-71b2-4e9d-988f-7fa70c2c0a09/) [[12.3]](https://consensus.app/papers/wang-scells-zeroshot-generative-large-language-models-for/w:3de1093b-57a7-4d2d-98e8-02949e02b88a/). Prompt-focused studies also show trade-offs: shorter or simpler prompts can raise recall, whereas richer prompts can improve precision or F1 [[18.3]](https://consensus.app/papers/adam-abosabie-prompt-engineering-of-large-language-models-for/w:c5412bd5-33e0-498c-a5c0-49f7c4425352/) [[18.4]](https://consensus.app/papers/adam-abosabie-prompt-engineering-of-large-language-models-for/w:c5412bd5-33e0-498c-a5c0-49f7c4425352/) [[22.1]](https://consensus.app/papers/han-mathrani-evaluating-prompting-strategies-and-large-language/w:1bdd1633-4f2b-473b-985a-85fa9d156a38/).

Model choice also matters, but not always as much as corpus or workflow. Later-generation models generally outperform earlier ones in systematic reviews [[3.2]](https://consensus.app/papers/laignelot-martin-large-language-models-show-promising-performance/w:960441ec-2858-46f1-9389-49ca3c8af497/) [[4.3]](https://consensus.app/papers/cao-sang-development-of-prompt-templates-for-large-language/w:7115a8ed-71b2-4e9d-988f-7fa70c2c0a09/). Still, software-engineering benchmarks found that differences between review datasets exceeded differences between LLMs, and no model achieved high recall with reasonable precision across all secondary studies [[23.1]](https://consensus.app/papers/huotala-kuutila-sesreval-dataset-for-evaluating-llms-in-the/w:441bd0b9-fa4c-4d74-b41a-a3464ab3ced9/) [[23.2]](https://consensus.app/papers/huotala-kuutila-sesreval-dataset-for-evaluating-llms-in-the/w:441bd0b9-fa4c-4d74-b41a-a3464ab3ced9/). Low-prevalence validation in environmental science found Gemini 2.0 Flash and Mistral Large had no false negatives on a 500-record dataset, whereas DeepSeek V3 maximized specificity but had sensitivity only 0.375, illustrating that metric choice strongly changes conclusions [[19.2]](https://consensus.app/papers/nawrath-merlina-validating-large-language-models-for-titleabstract/w:d94743f2-6ae0-45c9-ab23-e44d062cbaaf/) [[19.3]](https://consensus.app/papers/nawrath-merlina-validating-large-language-models-for-titleabstract/w:d94743f2-6ae0-45c9-ab23-e44d062cbaaf/) [[19.4]](https://consensus.app/papers/nawrath-merlina-validating-large-language-models-for-titleabstract/w:d94743f2-6ae0-45c9-ab23-e44d062cbaaf/).

Ensembles and multi-model collaboration often improve recall. Full-agreement screening across ChatGPT, Gemini, and Claude automatically classified about four in five abstracts and improved prespecified performance metrics for the concordant subset [[24.1]](https://consensus.app/papers/hilkenmeier-stoltenberg-using-full-agreement-across-multiple-large/w:ff94270f-c414-4a17-93a8-381bf1c0d9bf/) [[24.2]](https://consensus.app/papers/hilkenmeier-stoltenberg-using-full-agreement-across-multiple-large/w:ff94270f-c414-4a17-93a8-381bf1c0d9bf/) [[24.3]](https://consensus.app/papers/hilkenmeier-stoltenberg-using-full-agreement-across-multiple-large/w:ff94270f-c414-4a17-93a8-381bf1c0d9bf/). Collaborative LLM screening across five SRs achieved recall 98.5% and work-saved-over-sampling 63.5%, better than single models [[25.1]](https://consensus.app/papers/parmar-naqvi-collaborative-large-language-models-llms-are-all/w:b275bf39-9a95-4ab8-af22-b6d9c31249e8/) [[25.2]](https://consensus.app/papers/parmar-naqvi-collaborative-large-language-models-llms-are-all/w:b275bf39-9a95-4ab8-af22-b6d9c31249e8/) [[25.3]](https://consensus.app/papers/parmar-naqvi-collaborative-large-language-models-llms-are-all/w:b275bf39-9a95-4ab8-af22-b6d9c31249e8/). Majority voting and ensemble learning also improved screening performance across datasets with varied inclusion rates [[26.1]](https://consensus.app/papers/zhang-nezhad-performance-of-llms-in-citation-screening-a/w:0201d468-f088-488d-bb46-6432671d36a9/) [[26.2]](https://consensus.app/papers/zhang-nezhad-performance-of-llms-in-citation-screening-a/w:0201d468-f088-488d-bb46-6432671d36a9/).

| Study Type | Typical Strength | Typical Limitation | Example Papers |
|---|---|---|---|
| Retrospective medical validations | Often high recall | Comparator is published human decisions | Cao 2025; Sanghera 2025; Tran 2023/2024 [[4.1]](https://consensus.app/papers/cao-sang-development-of-prompt-templates-for-large-language/w:7115a8ed-71b2-4e9d-988f-7fa70c2c0a09/) [[5.2]](https://consensus.app/papers/sanghera-thirunavukarasu-highperformance-automated-abstract-screening-with/w:0abe9438-69af-490f-b9c2-2d5f3b1ec9f1/) [[6.1]](https://consensus.app/papers/sensitivity-specificity-and-avoidable-workload-of/w:02615dbb-9e23-47f4-9a4c-bfca87cffb60/) |
| Prospective or audited deployments | Strong workflow realism | Still limited audits or topic scope | Fagerberg 2026; Adam 2026; Mead 2026 [[20.4]](https://consensus.app/papers/fagerberg-sallander-audited-large-language-model-triage-for-systematic/w:fd3945b0-c8f3-4eab-ae05-9ed76ca60981/) [[20.2]](https://consensus.app/papers/fagerberg-sallander-audited-large-language-model-triage-for-systematic/w:fd3945b0-c8f3-4eab-ae05-9ed76ca60981/) [[21.3]](https://consensus.app/papers/mead-rajit-overcoming-high-volume-and-complexity-developing-a/w:76821eab-847b-4cb8-9934-e694260b13e4/) |
| Nonmedical and software reviews | Shows cross-domain testing | Often more variable and lower precision | Thode 2025; SESR-Eval 2025; Spillias 2026 [[27.1]](https://consensus.app/papers/thode-iftikhar-exploring-the-use-of-llms-for-the-selection-phase/w:a219a1fb-8302-442e-af9f-ae61f49bcbd3/) [[23.2]](https://consensus.app/papers/huotala-kuutila-sesreval-dataset-for-evaluating-llms-in-the/w:441bd0b9-fa4c-4d74-b41a-a3464ab3ced9/) [[28.1]](https://consensus.app/papers/spillias-avilaturriago-operationalising-llmassisted-screening-of/w:e93097f1-f454-4766-a3fe-d25e0b0d671a/) |
| Systematic syntheses | Broad overview | Heterogeneous methods and bias | Xie 2026; Laignelot 2026; Clark 2025 [[1.3]](https://consensus.app/papers/xie-weichang-performance-of-large-language-models-in-automated/w:7f523ec1-78c9-4b1c-b46c-7ae805789f25/) [[3.3]](https://consensus.app/papers/laignelot-martin-large-language-models-show-promising-performance/w:960441ec-2858-46f1-9389-49ca3c8af497/) [[8.2]](https://consensus.app/papers/clark-barton-generative-artificial-intelligence-use-in-evidence/w:182a3495-3275-4bc4-8fee-284218d3756b/) |

**Figure 4:** Study designs and recurring strengths and limitations

## Ranked Relevant Papers

Most relevant first, prioritizing direct systematic syntheses, large multi-review empirical validations, prospective deployments, and widely cited foundational evaluations. Preprint/final pairs are grouped where identifiable rather than counted twice.

| Rank | Paper | Type | Main Relevance | DOI |
|---|---|---|---|---|
| 1 | Performance of Large Language Models in Automated Medical Literature Screening: A Systematic Review and Meta‐Analysis | Systematic review/meta-analysis | Direct quantitative synthesis of screening studies | 10.1111/jebm.70166 |
| 2 | Evaluating large language models for title/abstract screening: a systematic review and meta-analysis & development of new tool | Systematic review/meta-analysis | Direct title/abstract screening meta-analysis | 10.21037/jmai-24-408 |
| 3 | Development of Prompt Templates for Large Language Model–Driven Screening in Systematic Reviews | Empirical multi-review validation | Large, direct abstract-screening benchmark across 10 SRs | 10.7326/annals-24-02189 |
| 4 | High-performance automated abstract screening with large language model ensembles | Empirical multi-review validation | Very large Cochrane benchmark with ensembles | 10.1093/jamia/ocaf050 |
| 5 | Audited large language model triage for systematic review screening in national clinical guideline production: validation and prospective deployment | Prospective deployment | Strongest real-world audited deployment | 10.64898/2026.06.02.26354724 |
| 6 | Large language models show promising performance for some systematic review tasks but call for cautious implementation: a systematic review | Systematic review | Broad SR-task synthesis with screening subgroup | 10.1016/j.jclinepi.2026.112221 |
| 7 | Generative artificial intelligence use in evidence synthesis: A systematic review | Systematic review | Broad evidence-synthesis review with screening results | 10.1017/rsm.2025.16 |
| 8 | The Use of Generative Artificial Intelligence in Systematic Literature Reviews: A Rapid Review of the Literature | Rapid review | Broad SLR task review; strongest evidence for screening | 10.1016/j.jval.2026.06.012 |
| 9 | Title and abstract screening for literature reviews using large language models: an exploratory study in the biomedical domain | Empirical validation | Foundational biomedical screening study | 10.1186/s13643-024-02575-4 |
| 10 | Evaluating the effectiveness of large language models in abstract screening: a comparative analysis | Empirical validation | Multi-model comparison across three benchmarks | 10.1186/s13643-024-02609-x |
| 11 | Can large language models replace humans in systematic reviews? Evaluating GPT-4's efficacy in screening and extracting data from peer-reviewed and grey literature in multiple languages | Empirical validation | High-profile negative-to-mixed study | 10.1002/jrsm.1715 |
| 12 | Sensitivity, specificity and avoidable workload of using a large language models for title and abstract screening in systematic reviews and meta-analyses | Empirical validation | Early direct pooled screening evaluation | 10.1101/2023.12.15.23300018 |
| 13 | Accuracy of Large Language Models for Literature Screening in Thoracic Surgery: Diagnostic Study | Empirical validation | Direct comparison with ML tools and prompt revision | 10.2196/67488 |
| 14 | Accelerating the pace and accuracy of systematic reviews using AI: a validation study | Empirical validation | High sensitivity, agreement, and time-savings | 10.1186/s13643-025-02997-8 |
| 15 | Human-Comparable Sensitivity of Large Language Models in Identifying Eligible Studies Through Title and Abstract Screening | Empirical validation | Layered GPT strategy focused on recall | 10.2196/52758 |
| 16 | Utilizing Large language models to select literature for meta-analysis shows workload reduction while maintaining a similar recall level as manual curation | Empirical validation | Multi-model pipeline with recall target | 10.1186/s12874-025-02569-3 |
| 17 | GPT-3.5 Turbo and GPT-4 Turbo in Title and Abstract Screening for Systematic Reviews | Empirical validation | Head-to-head GPT comparison with time data | 10.2196/64682 |
| 18 | Optimal large language models to screen citations for systematic reviews | Empirical validation | Direct comparison of four modern LLMs | 10.1017/rsm.2025.10014 |
| 19 | Role of Generative Artificial Intelligence in Assisting Systematic Review Process in Health Research: A Systematic Review | Systematic review | Broad systematic review with screening caution | 10.1016/j.jval.2025.07.001 |
| 20 | Large language models for conducting systematic reviews: on the rise, but not yet ready for use—a scoping review | Scoping review | Broad scoping review including study selection | 10.1016/j.jclinepi.2025.111746 |
| 21 | Transforming literature screening: The emerging role of large language models in systematic reviews | Empirical validation | 18-model comparison on three SRs | 10.1073/pnas.2411962122 |
| 22 | Compact large language models for title and abstract screening in systematic reviews | Empirical validation | Practical small-model feasibility and cost study | 10.1017/rsm.2025.10044 |
| 23 | Validation of large language models (Llama 3 and ChatGPT-4o mini) for title and abstract screening in biomedical systematic reviews | Empirical validation | Direct small-model benchmark | 10.1017/rsm.2025.15 |
| 24 | Automation of Systematic Reviews with Large Language Models | Empirical validation | End-to-end otto-SR, with strong screening phase | 10.1101/2025.06.13.25329541 |
| 25 | Screening articles for systematic reviews with ChatGPT | Empirical validation | Prompt-strategy study across five datasets | 10.1016/j.cola.2024.101287 |
| 26 | Zero-Shot Generative Large Language Models for Systematic Review Screening Automation | Empirical benchmark | Calibration and zero-shot benchmark | 10.1007/978-3-031-56027-9_25 |
| 27 | Operationalising LLM-assisted screening of literature to support systematic reviews | Empirical workflow study | Open-source environmental workflow with stop rules | 10.64898/2026.07.29.741127 |
| 28 | Evaluating human and LLM screening workflows in a conceptually complex scoping review | Empirical scoping-review study | Hard-case workflow and consistency test | 10.48550/arxiv.2608.26885 |
| 29 | SESR-Eval: Dataset for Evaluating LLMs in the Title-Abstract Screening of Systematic Reviews | Empirical benchmark | Large software-engineering benchmark | 10.1109/esem64174.2025.00053 |
| 30 | Exploring the use of LLMs for the selection phase in systematic literature studies | Empirical software-engineering study | High recall, low precision in SE SLRs | 10.1016/j.infsof.2025.107757 |
| 31 | Human-AI collaboration to identify literature for evidence synthesis | Empirical scoping-review study | Low omission achievable in hybrid screening | 10.1016/j.crsus.2024.100132 |
| 32 | Large language models for abstract screening in systematic- and scoping reviews: A diagnostic test accuracy study | Empirical diagnostic study | Direct SR and scoping review comparison | 10.1101/2024.10.01.24314702 |
| 33 | Leveraging LLMs for semi-automatic corpus filtration in systematic literature reviews | Empirical validation | Human-supervised consensus pipeline on 8,000+ papers | 10.1016/j.cag.2026.104537 |
| 34 | Batch Size Effects on Mid‐2025 State‐of‐the‐Art Large Language Model Performance in Automated Title and Abstract Screening | Empirical operational study | Strong modern batch-processing comparison | 10.1002/cesm.70082 |
| 35 | Cal-X: Enhancing Systematic Review Screening with LLMs and Next-Token Likelihood Calibration | Empirical calibration study | Recall-calibrated workload trade-off | 10.1109/fllm67465.2025.11391146 |
| 36 | Screening Automation for Systematic Reviews: A 5-Tier Prompting Approach Meeting Cochrane’s Sensitivity Requirement | Empirical prompting study | Zero wrong excludes on four reviews | 10.1109/fllm63129.2024.10852425 |
| 37 | Bio-SIEVE: Exploring Instruction Tuning Large Language Models for Systematic Review Automation | Empirical model-development study | Fine-tuned model outperforming ChatGPT | 10.48550/arxiv.2308.06610 |
| 38 | Validating Large Language Models for Title-Abstract Screening in Low-Prevalence Systematic Reviews | Empirical environmental study | Low-prevalence sensitivity/specificity trade-offs | 10.3390/info17050501 |
| 39 | Comparing supervised machine learning and large language models in title-abstract screening | Empirical comparison | Direct LLM vs classical ML comparison | 10.6084/m9.figshare.c.8527298 |
| 40 | Evaluating prompting strategies and large language models in systematic literature review screening | Empirical benchmark | Prompt-model interaction benchmark | 10.1017/rsm.2026.10110 |

**Figure 5:** Ranked key papers on LLM abstract screening

## Additional Relevant Papers

Other eligible empirical evaluations or syntheses identified in the corpus include: Performance and Consistency of Large Language Models in Key Labor‐Intensive Tasks of Systematic Reviews (10.1111/jep.70596); Performance of LLMs in Citation Screening: A Comparison Across Datasets with Varied Inclusion Rates (10.3233/shti251264); Stage-Aware Governance of Large Language Models (10.3390/systems14020153); Collaborative large language models are all you need for screening in systematic reviews (10.64898/2026.02.07.26345640); LLM-based Multi-Agent Collaboration for Abstract Screening towards Automated Systematic Reviews (10.1101/2025.08.11.25333429); Leveraging ChatGPT for systematic reviews: how accurate is it for screening by title and abstract? (10.1093/eurpub/ckae144.410); Assessing the Ability of ChatGPT to Screen Articles for Systematic Reviews (10.48550/arxiv.2307.06464); Enhancing title and abstract screening for systematic reviews with GPT-3.5 turbo (10.1136/bmjebm-2023-112678); Assessing the performance of large language models in literature screening for pharmacovigilance (10.3389/fdsfr.2024.1379260); Performance Comparison of Large Language Models for Efficient Literature Screening (10.3390/biomedinformatics5020025); Can large language models fully automate or partially assist paper selection in systematic reviews? (10.1136/bjo-2024-326254); Accelerating clinical evidence synthesis with large language models (10.1038/s41746-025-01840-7); LLMscreen (10.21203/rs.3.rs-5063165/v1); Fine-Tuning A Large Language Model for Systematic Review Screening (10.48550/arxiv.2603.24767); From Automation to Validation: Assessing Human–LLM Agreement in Systematic Reviews of Venture Capital Investment Strategies (10.1109/sami68106.2026.11420449); Empirical Evaluation of Open Source Large Language Models for Paper Selection: Are LLMs Trustworthy Tools for Scoping Reviews? (10.1109/saner-c67878.2026.00047); Large language models for literature screening in conceptually complex and interdisciplinary reviews (10.1108/ajim-06-2025-0363); Knowledge Synthesis Review Framework (10.48550/arxiv.2608.12741); Overcoming high volume and complexity: Developing a large language model-assisted scoping review method for identifying long-term caesarean section outcomes (10.1016/j.annepidem.2026.110319); A Hybrid Delphi-Inspired Expert–LLM Workflow for Efficient Evidence Screening in Systematic Reviews (10.3233/shti260255); Cost-Efficient Large Language Model-Assisted Title and Abstract Screening for Systematic Reviews: Method Evaluation and Validation (10.21203/rs.3.rs-10909832/v1); A comparative study of screening performance between abstrackr and GPT models (10.1186/s12911-025-03138-w); Artificial Intelligence Tools for Automating Evidence Synthesis: Scoping Review (10.2196/81597); Machine Learning Tools To (Semi-)Automate Evidence Synthesis: A Rapid Review and Evidence Map (10.23970/ahrqepcwhitepapermachine2); Can generative AI reliably synthesise literature? exploring hallucination issues in ChatGPT (10.1007/s00146-025-02406-7); The Promise and Challenges of Using LLMs to Accelerate the Screening Process of Systematic Reviews (10.1145/3661167.3661172); Understanding LLMs in Title-Abstract Screening: From Disagreements to Recommendations (10.1007/978-3-032-36587-3_16); and SciLitBench: Benchmark and Design Principles for LLM-Powered Systematic Literature Reviews (10.48550/arxiv.2609.05505) [[29.1]](https://consensus.app/papers/liu-wang-performance-and-consistency-of-large-language/w:4e49cdb7-0411-40a6-876c-28f23030f830/) [[26.3]](https://consensus.app/papers/zhang-nezhad-performance-of-llms-in-citation-screening-a/w:0201d468-f088-488d-bb46-6432671d36a9/) [[30.1]](https://consensus.app/papers/kim-shin-stageaware-governance-of-large-language-models/w:6a06e2d5-c052-4d03-8cb3-86b939e4633d/) [[25.2]](https://consensus.app/papers/parmar-naqvi-collaborative-large-language-models-llms-are-all/w:b275bf39-9a95-4ab8-af22-b6d9c31249e8/) [[31.1]](https://consensus.app/papers/llmbased-multiagent-collaboration-for-abstract/w:7574d307-6f26-4975-a646-63d2885408d8/) [[32.1]](https://consensus.app/papers/sciurti-migliara-leveraging-chatgpt-for-systematic-reviews-how/w:bf16ff18-c99a-4970-8661-05233a8c1d24/) [[33.1]](https://consensus.app/papers/syriani-dávid-assessing-the-ability-of-chatgpt-to-screen/w:6c69855f-4c37-407f-a8a5-674f872ae14b/) [[34.1]](https://consensus.app/papers/li-wu-assessing-the-performance-of-large-language-models/w:f35714a7-f4e1-4a9c-a8c9-e79323e074ed/) [[35.1]](https://consensus.app/papers/colangelo-guizzardi-performance-comparison-of-large-language-models/w:b936ce1a-9cbd-4a17-adf6-4c98e9116046/) [[36.1]](https://consensus.app/papers/chen-jiang-can-large-language-models-fully-automate-or/w:9034941e-7182-4f2c-8d1e-5008cc301a89/) [[37.1]](https://consensus.app/papers/wang-cao-accelerating-clinical-evidence-synthesis-with/w:7ff94013-5606-4e8e-900a-0078c8c79135/) [[38.1]](https://consensus.app/papers/xia-ye-llmscreen-a-python-package-for-systematic-review/w:48e751c0-f6db-4810-9676-ee02345eda97/) [[39.1]](https://consensus.app/papers/yamoah-schroeder-finetuning-a-large-language-model-for-systematic/w:8be431fc-a8de-48ef-bd52-f2247abf7310/) [[40.1]](https://consensus.app/papers/árendás-haidegger-from-automation-to-validation-assessing-human–llm/w:c76746cc-8a0c-489b-ad88-171f40d30bba/) [[41.1]](https://consensus.app/papers/safarpour-balogh-empirical-evaluation-of-open-source-large-language/w:ff5ca3e6-8e91-497c-824e-8573e110c3b5/) [[42.1]](https://consensus.app/papers/cheng-dong-large-language-models-for-literature-screening-in/w:376a2bfa-49c2-4b9e-a266-ed447144f936/) [[43.1]](https://consensus.app/papers/shafqat-patterson-knowledge-synthesis-review-framework-tasklevel/w:e2fd6475-fd9f-486a-8e4a-42a5a4d91d22/) [[21.2]](https://consensus.app/papers/mead-rajit-overcoming-high-volume-and-complexity-developing-a/w:76821eab-847b-4cb8-9934-e694260b13e4/) [[44.1]](https://consensus.app/papers/pournik-watts-a-hybrid-delphiinspired-expert–llm-workflow-for/w:fbdb248e-f91c-4836-978b-912ad0ab4c4c/) [[45.1]](https://consensus.app/papers/belenki-astanin-costefficient-large-language-modelassisted-title/w:be0d876a-7e96-4794-bd93-545de80fe388/) [[46.1]](https://consensus.app/papers/xu-zhao-a-comparative-study-of-screening-performance/w:d14c91ce-aa02-4b35-b571-969ad4a85775/) [[47.1]](https://consensus.app/papers/harasgama-pearce-artificial-intelligence-tools-for-automating/w:66c3e558-212c-40cd-9207-f6b43d33a546/) [[48.1]](https://consensus.app/papers/adam-davies-machine-learning-tools-to-semiautomate-evidence/w:924230eb-4d7d-49cd-9076-1ac68ab968a1/) [[49.1]](https://consensus.app/papers/adel-alani-can-generative-ai-reliably-synthesise-literature/w:76d2853a-6032-429d-a13b-d23c05c1b098/) [[50.1]](https://consensus.app/papers/huotala-kuutila-the-promise-and-challenges-of-using-llms-to/w:e9690ab6-bcb4-486a-b640-645152251a10/) [[51.1]](https://consensus.app/papers/mäntylä-matsubara-understanding-llms-in-titleabstract-screening-from/w:89645904-a230-446c-a47b-abe75b2fab62/) [[52.1]](https://consensus.app/papers/zabaleta-lin-scilitbench-benchmark-and-design-principles-for/w:a6e7d49f-ee9b-4448-8da5-92158c8bb748/).

LLM screening evidence has moved from small retrospective experiments to large benchmarks and early prospective deployment, and the most important shift is that some validated high-recall workflows now appear operationally useful. The biggest open question is whether independently audited, cross-domain prospective studies can show consistently near-perfect recall without excessive false positives or unstable behavior.
 
_These search results were found and analyzed using Consensus, an AI-powered search engine for research. Try it at https://consensus.app. © 2026 Consensus NLP, Inc. Personal, non-commercial use only; redistribution requires copyright holders’ consent._
 
## References
 
`1.` Xie C, Weichang K, Pi L, et al. Performance of Large Language Models in Automated Medical Literature Screening: A Systematic Review and Meta‐Analysis. *Journal of Evidence-Based Medicine.* 2026;19:e70166-e70166. doi:10.1111/jebm.70166 · [Access through your institution](#institutional-link-redacted)
 
> [1.1] In title and abstract screening, the pooled sensitivity was 0.92 (95% confidence interval [CI]: 0.81-0.96) and pooled specificity was 0.94 (95% CI: 0.90-0.97). (Abstract)
 
> [1.2] Prompt strategies incorporating examples or chain-of-thought reasoning were associated with higher sensitivity than strategies without these approaches (0.95 vs. 0.86, p < 0.01). (Abstract)
 
> [1.3] Results: Eighteen studies published between 2023 and 2025 were included. (Abstract)
 
`2.` Kim JK, Rickard M, Dangle P, et al. Evaluating large language models for title/abstract screening: a systematic review and meta-analysis & development of new tool. *Journal of Medical Artificial Intelligence.* 2025;8:34-34. doi:10.21037/jmai-24-408 · [Access through your institution](#institutional-link-redacted)
 
> [2.1] The SROC analysis indicated overall excellent performance with sensitivity and specificity approaching 90%, with overall low risk of bias. (Abstract)
 
`3.` Laignelot F, Martin GL, Ossman M, et al. Large language models show promising performance for some systematic review tasks but call for cautious implementation: a systematic review. *Journal of Clinical Epidemiology.* 2026;194:112221-112221. doi:10.1016/j.jclinepi.2026.112221 · [Access through your institution](#institutional-link-redacted)
 
> [3.1] For title and abstract screening, overall median PPA was 0.92 (IQR 0.69-0.98) and median NPA was 0.89 (0.72-0.95). (Abstract)
 
> [3.2] Late-generation LLMs released after GPT-4 seemed to provide higher performance than earlier models. (Abstract)
 
> [3.3] Results: From 3889 unique references, we included 63 studies of which 52 reporting performance metrics for a total of 148 LLM performance assessments. (Abstract)
 
`4.` Cao C, Sang J, Arora R, et al. Development of Prompt Templates for Large Language Model–Driven Screening in Systematic Reviews. *Annals of Internal Medicine.* 2025;178:389-401. doi:10.7326/annals-24-02189 · [Access through your institution](#institutional-link-redacted)
 
> [4.1] Results: Optimized prompts using GPT4-0125-preview achieved a weighted sensitivity of 97.7% (range, 86.7% to 100%) and specificity of 85.2% (range, 68.3% to 95.9%) in abstract screening and weighted sensitivity of 96.5% (range, 89.7% to 100.0%) and specificity of 91.2% (range, 80.7% to 100%) in full-text screening across 10 SRs. (Abstract)
 
> [4.2] In contrast, zero-shot prompts had poor sensitivity (49.0% abstract, 49.1% full-text). (Abstract)
 
> [4.3] Across LLMs, Claude-3.5 (Anthropic) and GPT4 variants had similar performance, whereas Gemini Pro (Google) and GPT3.5 (OpenAI) models underperformed. (Abstract)
 
`5.` Sanghera R, Thirunavukarasu AJ, Khoury ME, et al. High-performance automated abstract screening with large language model ensembles. *Journal of the American Medical Informatics Association.* 2025;32:893-904. doi:10.1093/jamia/ocaf050 · [Access through your institution](#institutional-link-redacted)
 
> [5.1] In addition, 66 LLM-human and LLM-LLM ensembles exhibited perfect sensitivity with a maximal precision of 0.458 with the development dataset, decreasing to 0.1450 over the comprehensive dataset; but conferring workload reductions ranging between 37.55% and 99.11%. (Abstract)
 
> [5.2] When evaluated on the comprehensive dataset, the best performing LLM-prompt combinations exhibited consistent sensitivity (range 0.756-1.000) but diminished precision (range 0.004-0.096) due to class imbalance. (Abstract)
 
> [5.3] Performance variation between reviews highlights the importance of domain-specific validation before autonomous deployment. (Abstract)
 
`6.` Sensitivity, specificity and avoidable workload of using a large language models for title and abstract screening in systematic reviews and meta-analyses. *medRxiv.* 2023. doi:10.1101/2023.12.15.23300018
 
> [6.1] Pooled estimates of sensitivity and specificity were 97.1% (95%CI 89.6% to 99.2%) and 37.7%, (95%CI 18.4% to 61.9%), respectively. (Abstract)
 
> [6.2] Their use to “triage” citations before human assessment could reduce the workload of evidence synthesis. (Abstract)
 
`7.` Fleurence R, Qureshı R, Aggarwal R, et al. The Use of Generative Artificial Intelligence in Systematic Literature Reviews: A Rapid Review of the Literature. *Value in Health.* 2026. doi:10.1016/j.jval.2026.06.012 · [Access through your institution](#institutional-link-redacted)
 
> [7.1] Selected high-quality evaluations reported sensitivities ≥ 90%, workload reductions of 27% to 71%, and human-comparable or superior performance in calibrated human-in-the-loop workflows. (Abstract)
 
`8.` Clark JM, Barton B, Albarqouni L, et al. Generative artificial intelligence use in evidence synthesis: A systematic review. *Research Synthesis Methods.* 2025;16:601-619. doi:10.1017/rsm.2025.16 · [Access through your institution](#institutional-link-redacted)
 
> [8.1] Conclusion: Our review shows that the current evidence does not support GenAI use in evidence synthesis without human involvement or oversight. (Abstract)
 
> [8.2] Results: We identified 3,071 unique records, 19 of which were included in our review. (Abstract)
 
`9.` Rashid M, Yi CS, Sathapanasiri T, et al. Role of Generative Artificial Intelligence in Assisting Systematic Review Process in Health Research: A Systematic Review. *Value in Health.* 2025;28:1665-1682. doi:10.1016/j.jval.2025.07.001 · [Access through your institution](#institutional-link-redacted)
 
> [9.1] However, because of inconsistent reliability, GAI is not recommended for literature search and study selection as it may retrieve nonrelevant articles and yield inconsistent results. (Abstract)
 
`10.` Khraisha Q, Put SM, Kappenberg J, Warraitch A, Hadfield K. Can large language models replace humans in systematic reviews? Evaluating GPT ‐4's efficacy in screening and extracting data from peer‐reviewed and grey literature in multiple languages. *Research Synthesis Methods.* 2024;15:616-626. doi:10.1002/jrsm.1715 · [Access through your institution](#institutional-link-redacted)
 
> [10.1] Adjusting for these caused performance scores to drop across all stages: for data extraction, performance was moderate, and for screening, it ranged from none in highly balanced literature datasets (~1:1) to moderate in those datasets where the ratio of inclusion to exclusion in studies was imbalanced (~1:3). (Abstract)
 
`11.` Figalová N, Huestegge L, Böckler A. Evaluating human and LLM screening workflows in a conceptually complex scoping review: Recall--workload trade-offs and run-to-run consistency. *arXiv.* 2026;abs/2608.26885. doi:10.48550/arxiv.2608.26885
 
> [11.1] The human workflows and two GPT-5.4 file-batch runs retained 42.2-45.0% of records while achieving 82.3-82.9% recall. (Abstract)
 
> [11.2] No workflow recovered all verified eligible records. (Abstract)
 
> [11.3] Gemini 3.1 file batches achieved the highest recall (83.9%) but retained 56.7% of records. (Abstract)
 
> [11.4] Two nominally identical GPT-5.4 file-batch runs agreed on 91.7% of records but differed on 94 records, including 29 verified eligible records retained by only one run. (Abstract)
 
`12.` Wang S, Scells H, Zhuang S, Potthast M, Koopman B, Zuccon G. Zero-Shot Generative Large Language Models for Systematic Review Screening Automation. *Lecture notes in computer science.* 2024;abs/2401.06320:403-420. doi:10.1007/978-3-031-56027-9_25
 
> [12.1] This study investigates the effectiveness of using zero-shot large language models (LLMs) for automatic screening. (Abstract)
 
> [12.2] We evaluate the effectiveness of eight different LLMs and investigate a calibration technique that uses a predefined recall threshold to determine whether a publication should be included in a systematic review. (Abstract)
 
> [12.3] Our comprehensive evaluation using five standard test collections shows that instruction fine-tuning plays an important role in screening, that calibration renders LLMs practical for achieving a targeted recall, and that combining both with an ensemble of zero-shot models saves significant screening time compared to state-of-the-art approaches. (Abstract)
 
`13.` Dennstädt F, Zink J, Putora PM, Hastings J, Čihorić N. Title and abstract screening for literature reviews using large language models: an exploratory study in the biomedical domain. *Systematic Reviews.* 2024;13:158-158. doi:10.1186/s13643-024-02575-4 · [Access through your institution](#institutional-link-redacted)
 
> [13.1] Regarding sensitivity/specificity, the classifiers yielded 94.48%/31.78% for the FlanT5 model, 97.58%/19.12% for the OpenHermes-NeuralChat model, 81.93%/75.19% for the Mixtral model and 97.58%/38.34% for the Platypus 2 model on the ten published data sets. (Abstract)
 
> [13.2] The same classifiers yielded 100% sensitivity at a specificity of 12.58%, 4.54%, 62.47%, and 24.74% on the newly created data set. (Abstract)
 
`14.` Syriani E, Dávid I, Kumar G. Screening articles for systematic reviews with ChatGPT. *Journal of Computer Languages.* 2024;80:101287-101287. doi:10.1016/j.cola.2024.101287 · [Access through your institution](#institutional-link-redacted)
 
> [14.1] In particular, we investigate the effectiveness of different prompt strategies for automating the article screening process using five real SR datasets. (Abstract)
 
> [14.2] Our results show that ChatGPT can reach up to 82% accuracy. (Abstract)
 
> [14.3] The best performing prompts specify exclusion criteria and avoid negative shots. (Abstract)
 
`15.` Dai Z, Wang F, Shen C, et al. Accuracy of Large Language Models for Literature Screening in Thoracic Surgery: Diagnostic Study. *Journal of Medical Internet Research.* 2025;27:e67488-e67488. doi:10.2196/67488 · [Access through your institution](#institutional-link-redacted)
 
> [15.1] Title and abstract screening achieved a pooled sensitivity of 0.73 (95% CI 0.57-0.85) and specificity of 0.99 (95% CI 0.97-0.99), with an AUC of 0.97 (95% CI 0.96-0.99). (Abstract)
 
> [15.2] Post hoc revisions improved sensitivity to 0.98 (95% CI 0.74-1.00) while maintaining high specificity (0.98, 95% CI 0.94-0.99). (Abstract)
 
> [15.3] In comparison, the pooled sensitivity and specificity of ASReview tool-assisted screening were 0.58 (95% CI 0.53-0.64) and 0.97 (95% CI 0.91-0.99), respectively, with an AUC of 0.66 (95% CI 0.62-0.70). (Abstract)
 
> [15.4] The pooled sensitivity and specificity of Abstrackr tool-assisted screening were 0.48 (95% CI 0.35-0.62) and 0.96 (95% CI 0.88-0.99), respectively, with an AUC of 0.78 (95% CI 0.74-0.82). (Abstract)
 
`16.` Zhan JJ, Suvada K, Xu M, et al. Accelerating the pace and accuracy of systematic reviews using AI: a validation study. *Systematic Reviews.* 2025;15:24-24. doi:10.1186/s13643-025-02997-8 · [Access through your institution](#institutional-link-redacted)
 
> [16.1] Results: Review Copilot's sensitivity and specificity for title/abstract screening were 99.2% and 83.6%, respectively, and 97.6% and 47.4% for full-text screening. (Abstract)
 
> [16.2] The average agreement between two runs was 95.4%, with a kappa statistic of 0.83. (Abstract)
 
> [16.3] Review Copilot screened in one-quarter of the time compared to humans. (Abstract)
 
`17.` Fagerberg P, Sallander O, Patil KV, et al. Batch Size Effects on Mid‐2025 State‐of‐the‐Art Large Language Model Performance in Automated Title and Abstract Screening. *Cochrane Evidence Synthesis and Methods.* 2026;4:e70082-e70082. doi:10.1002/cesm.70082 · [Access through your institution](#institutional-link-redacted)
 
`18.` Adam TJ, Abosabie SA, Dittmer M, et al. Prompt engineering of large language models for paper screening in medical meta-analyses and systematic reviews: A prospective comparative study. *Research Synthesis Methods.* 2026;17:939-956. doi:10.1017/rsm.2026.10093 · [Access through your institution](#institutional-link-redacted)
 
> [18.1] Across 12,360 pipeline runs, LLMs versus MA/SRs reached average recall/sensitivity = 83.6 ± 17.0%, precision = 18.5 ± 15.6%, specificity = 36.6 ± 23.7% F1-score = 27.6 ± 17.2%, and accuracy = 61.1 ± 11.0%. (Abstract)
 
> [18.2] In LLM-base preselection, top-performing F1-score prompts (recall/sensitivity = 72.2%, specificity = 66.1%, precision = 28.6%) would reduce screening demands by 34.5%-37.5%, saving 8.4-8.8 weeks of work and 17,592-18,552. (Abstract)
 
> [18.3] Recall/sensitivity increased with less MA/SR information contrasting F1-score results, which highlights a recall/sensitivity-precision/specificity trade-off. (Abstract)
 
> [18.4] F1-score increased with detailed MA/SR information, while recall/sensitivity increased with shorter, zeroshot prompts. (Abstract)
 
`19.` Nawrath M, Merlina A, Knight J, Welch SA, Rashidian M, Seifert-Dähnn I. Validating Large Language Models for Title-Abstract Screening in Low-Prevalence Systematic Reviews: An Environmental Science Case Study. *Information.* 2026;17:501. doi:10.3390/info17050501 · [Access through your institution](#institutional-link-redacted)
 
> [19.1] Our findings demonstrate that models optimised for recall are better aligned with systematic review objectives, even when this comes at the cost of increased false positives and downstream screening effort. (Discussion)
 
> [19.2] Gemini 2.0 Flash and Mistral Large showed no false negatives (1.00) but differed in specificity (0.858 vs. 0.697) and accuracy (0.860 vs. 0.702). (Abstract)
 
> [19.3] In contrast, DeepSeek V3 maximised specificity (0.980) and accuracy (0.970) but demonstrated lower sensitivity (0.375). (Abstract)
 
> [19.4] Our results highlight a fundamental sensitivity-specificity trade-off, with conclusions dependent on the evaluation framework chosen. (Abstract)
 
`20.` Fagerberg P, Sallander O, Patil KV, et al. Audited large language model triage for systematic review screening in national clinical guideline production: validation and prospective deployment. *medRxiv.* 2026. doi:10.64898/2026.06.02.26354724
 
> [20.1] On the 419-review selection benchmark, the selected Gemini-3-flash plus GPT-5.1 ensemble achieved 98.0% (95% CI, 97.3–98.7) mean review-level sensitivity, while topic-matched validation yielded 96.7% sensitivity (95% CI, 93.7–98.9). (Abstract)
 
> [20.2] Prospective deployment screened 74,679 records, placed 63,858 (85.5%) in the AI-excluded pool and reduced estimated first-pass screening effort from 415 to 34 person-days. (Abstract)
 
> [20.3] Across 600 randomly sampled AI-excluded records from the migraine and dementia programmes, none was confirmed as a final false negative after post-unblinding adjudication; across the completed 680-record audit, all 38 final retained records had been AI flagged, whereas locked blinded human consensus missed seven. (Abstract)
 
> [20.4] The same locked model pair was then used prospectively across 24 systematic reviews in two national guideline programmes. (Abstract)
 
`21.` Mead E, Rajit D, Scarf VL, Callander EJ. Overcoming high volume and complexity: Developing a large language model-assisted scoping review method for identifying long-term caesarean section outcomes. *Annals of Epidemiology.* 2026;124:110319-110319. doi:10.1016/j.annepidem.2026.110319 · [Access through your institution](#institutional-link-redacted)
 
> [21.1] Results: The workflow reduced the human manual screening burden by 96%. (Abstract)
 
> [21.2] Validation demonstrated an estimated sensitivity of 89.9% (95% confidence interval; CI 87.3-92.1%), specificity of 96.4% (95% CI 96.2-96.5%), and false negative rate of 0.18% (95% CI 0.09-0.35%), achieving accuracy comparable to dual-human review. (Abstract)
 
> [21.3] The workflow's accuracy was validated against a large-scale manual audit. (Abstract)
 
`22.` Han B, Mathrani A, Wanniarachchi VU, Sušnjak T. Evaluating prompting strategies and large language models in systematic literature review screening: Relevance and task-stage classification. *Research Synthesis Methods.* 2026;abs/2510.16091:1-40. doi:10.1017/rsm.2026.10110 · [Access through your institution](#institutional-link-redacted)
 
> [22.1] Results show pronounced model-prompt interaction effects within this SLR-automation corpus: zero-shot maximizes recall for high-sensitivity relevance screening; CoT-few-shot yields stronger precision and F1; and self-reflection underperforms due to over-inclusivity and instability across models. (Abstract)
 
`23.` Huotala A, Kuutila M, Mäntylä M. SESR-Eval: Dataset for Evaluating LLMs in the Title-Abstract Screening of Systematic Reviews. *Proceedings of the ... ACM-IEEE International Symposium on Empirical Software Engineering and Measurement/International Symposium on Empirical Software Engineering and Measurement.* 2025. doi:10.1109/esem64174.2025.00053
 
> [23.1] Most LLMs performed similarly and the differences in screening accuracy between secondary studies are greater than differences between LLMs. (Body)
 
> [23.2] At present, LLMs are not yet recommended for automating the title-abstract screening process, since accuracy varies widely across secondary studies, and no LLM managed a high recall with reasonable precision. (Body)
 
`24.` Hilkenmeier F, Stoltenberg M, Stierle CMG. Using full agreement across multiple large language models for title-and-abstract screening in systematic reviews: a proof-of-concept. *Systematic Reviews.* 2026;15:191. doi:10.1186/s13643-026-03228-4 · [Access through your institution](#institutional-link-redacted)
 
> [24.1] Methods: We propose and evaluate a full-agreement approach using three commercially available LLMs from different model families (ChatGPT, Gemini, and Claude), in which automated classification decisions are only accepted when all three models assign the same label. (Abstract)
 
> [24.2] Results: Across the six datasets, approximately four in five abstracts received full agreement across models and could therefore be classified automatically. (Abstract)
 
> [24.3] For this subset of abstracts, classification performance was consistently higher than that of previous automated approaches using LLMs, with statistically significant improvements in all prespecified performance metrics. (Abstract)
 
`25.` Parmar M, Naqvi SAA, Warraich K, et al. Collaborative large language models (LLMs) are all you need for screening in systematic reviews. *medRxiv.* 2026. doi:10.64898/2026.02.07.26345640
 
> [25.1] The individual models, GPT-4, Claude-3-Sonnet, and Gemini-Pro-1.0 exhibited a high precision for exclusion, achieving 99.7%, 99.7%, and 99.2% and high recall for inclusion achieving 95.5%, 96.6% and 85.7%, respectively. (Abstract)
 
> [25.2] However, the collaborative approach utilizing the two best-performing models (GPT-4 and Claude-3S) achieved an average precision of 99.9% and a recall of 98.5% (across all collaborative approaches). (Abstract)
 
> [25.3] Furthermore, the proposed collaborative approach resulted in an average WSS of 63.5%, compared to the average WSS of 45.2% for individual models. (Abstract)
 
`26.` Zhang Z, Nezhad MJM, Gupta P, Topaz M, Zolnoori M. Performance of LLMs in Citation Screening: A Comparison Across Datasets with Varied Inclusion Rates. *Studies in health technology and informatics.* 2025;329:1886-1887. doi:10.3233/shti251264
 
> [26.1] Majority voting and ensemble learning were applied to enhance performance. (Abstract)
 
> [26.2] Overall, ensemble learning and majority voting improved performance in citation screening. (Abstract)
 
> [26.3] Results showed that no single LLM consistently excelled across the datasets, with sensitivity and specificity influenced by inclusion rates. (Abstract)
 
`27.` Thode L, Iftikhar U, Méndez D. Exploring the use of LLMs for the selection phase in systematic literature studies. *Information and Software Technology.* 2025;184:107757-107757. doi:10.1016/j.infsof.2025.107757 · [Access through your institution](#institutional-link-redacted)
 
> [27.1] Results: Our results show a high average recall of up to 98% combined with a precision of 27% in a single LLM approach and an average recall of 99% with a precision of 27% in a two-model approach replicating a two-reviewer procedure. (Abstract)
 
`28.` Spillias S, Avila-Turriago L, Brown CJ, et al. Operationalising LLM-assisted screening of literature to support systematic reviews. *bioRxiv.* 2026. doi:10.64898/2026.07.29.741127
 
> [28.1] Against the established open-source active-learning tool ASReview , this label-free ranking reached the same recall target at lower human workload on seven of the ten reviews (39% versus 42% of the corpus on average). (Abstract)
 
`29.` Liu Y, Wang X, Zhou Z, et al. Performance and Consistency of Large Language Models in Key Labor‐Intensive Tasks of Systematic Reviews. *Journal of Evaluation in Clinical Practice.* 2026;32:e70596-e70596. doi:10.1111/jep.70596 · [Access through your institution](#institutional-link-redacted)
 
> [29.1] In screening, models showed lower precision (0.27-0.40) but high recall (0.83-0.91) and specificity (0.83-0.91). (Abstract)
 
`30.` Kim J, Shin H. Stage-Aware Governance of Large Language Models: Managing Uncertainty and Human Oversight in AI-Assisted Literature Review Systems. *Systems.* 2026;14:153. doi:10.3390/systems14020153 · [Access through your institution](#institutional-link-redacted)
 
> [30.1] While LLMs closely matched expert decisions during screening (precision 0.83–0.91; F1 up to 0.89; Cohen’s κ 0.65–0.85), performance degraded substantially at the eligibility stage (F1 0.58–0.65; κ 0.52–0.62), indicating increased epistemic uncertainty when fine-grained criteria must be inferred from abstract-level information. (Abstract)
 
`31.` LLM-based Multi-Agent Collaboration for Abstract Screening towards Automated Systematic Reviews. *medRxiv.* 2025. doi:10.1101/2025.08.11.25333429
 
> [31.1] Majority voting was overall the best strategy, achieving the highest MAP 0.462 and 0.341 on subsets of SRs about clinical intervention and diagnostic technology assessment, respectively, with WSS@95% 0.606 and 0.680, enabling in theory up to 68% workload reduction at 95% recall of all relevant studies. (Abstract)
 
`32.` Sciurti A, Migliara G, Isonne C, et al. Leveraging ChatGPT for systematic reviews: how accurate is it for screening by title and abstract?. *European Journal of Public Health.* 2024;34:ckae144.410. doi:10.1093/eurpub/ckae144.410 · [Access through your institution](#institutional-link-redacted)
 
> [32.1] Using records included by title and abstract as a reference, prompt B with a rating cut-off of 3 provided 82% sensitivity, 88% specificity and 99% negative predictive value (NPV). (Abstract)
 
`33.` Syriani E, Dávid I, Kumar G. Assessing the Ability of ChatGPT to Screen Articles for Systematic Reviews. *arXiv.* 2023;abs/2307.06464. doi:10.48550/arxiv.2307.06464
 
> [33.1] We assess the consistency, classification performance, and generalizability of ChatGPT in screening articles for SRs and compare these figures with those of traditional classifiers used in SR automation. (Abstract)
 
`34.` Li D, Wu L, Zhang M, et al. Assessing the performance of large language models in literature screening for pharmacovigilance: a comparative study. *Frontiers in Drug Safety and Regulation.* 2024;4:1379260-1379260. doi:10.3389/fdsfr.2024.1379260 · [Access through your institution](#institutional-link-redacted)
 
> [34.1] The findings highlight the promising potential of LLMs in literature screening, achieving a reproducibility of 93%, sensitivity of 97%, and specificity of 67% showcasing notable strengths in terms of reproducibility and sensitivity, although with moderate specificity. (Abstract)
 
`35.` Colangelo MT, Guizzardi S, Meleti M, Calciolari E, Galli C. Performance Comparison of Large Language Models for Efficient Literature Screening. *BioMedInformatics.* 2025;5:25. doi:10.3390/biomedinformatics5020025 · [Access through your institution](#institutional-link-redacted)
 
> [35.1] Results: Claude 3 Haiku, GPT-3.5 Turbo, and GPT-4o consistently achieved high recall, though their precision varied in the quartile with the highest similarity, where false positives increased. (Abstract)
 
`36.` Chen H, Jiang Z, Liu X, et al. Can large language models fully automate or partially assist paper selection in systematic reviews?. *British Journal of Ophthalmology.* 2025;109:962-966. doi:10.1136/bjo-2024-326254 · [Access through your institution](#institutional-link-redacted)
 
> [36.1] On the other hand, the LLM-SA approach not only successfully included 82.7% (81 out of 98) of these papers but also correctly excluded 92.2% of 4497 irrelevant papers. (Abstract)
 
`37.` Wang Z, Cao L, Danek BP, Jin Q, Lu Z, Sun J. Accelerating clinical evidence synthesis with large language models. *npj Digital Medicine.* 2025;8:509-509. doi:10.1038/s41746-025-01840-7 · [Access through your institution](#institutional-link-redacted)
 
> [37.1] In a pilot study, human-AI collaboration with TrialMind improved recall by 71.4% and reduced screening time by 44.2%, while in data extraction, accuracy increased by 23.5% with a 63.4% time reduction. (Abstract)
 
`38.` Xia Z, Ye J, Hu B, Qiang Q, Debnath R. LLMscreen: A Python Package for Systematic Review Screening of Scientific Texts Using Prompt Engineering. *Research Square.* 2024. doi:10.21203/rs.3.rs-5063165/v1
 
> [38.1] The k-value setting approach emerged as the most effective, achieving a precision of 0.649 and reducing the average error rate to 0.4%, significantly lower than the 10.76% error rate typically observed among human reviewers. (Abstract)
 
`39.` Yamoah KA, Schroeder NL, Dorley E, Rani N, Schutz C. Fine-Tuning A Large Language Model for Systematic Review Screening. *arXiv.* 2026;abs/2603.24767. doi:10.48550/arxiv.2603.24767
 
> [39.1] When run on the full dataset of 8,277 studies, the fine-tuned model had 86.40% agreement with the human coder, a 91.18% true positive rate, a 86.38% true negative rate, and perfect agreement across multiple inference runs. (Abstract)
 
`40.` Árendás C, Haidegger TP, Zrubka Z. From Automation to Validation: Assessing Human–LLM Agreement in Systematic Reviews of Venture Capital Investment Strategies. *IEEE World Symposium on Applied Machine Intelligence and Informatics (SAMI).* 2026. doi:10.1109/sami68106.2026.11420449
 
> [40.1] The ensemble achieved 61 % overall accuracy, precision = 70.6 %, recall = 93.3 %, and Cohen’s κ = 0.72, indicating substantial agreement. (Abstract)
 
`41.` Safarpour H, Balogh G, Orban AJ. Empirical Evaluation of Open Source Large Language Models for Paper Selection: Are LLMs Trustworthy Tools for Scoping Reviews?. *IEEE International Conference on Software Analysis, Evolution and Reengineering - Companion (SANER-C).* 2026. doi:10.1109/saner-c67878.2026.00047
 
> [41.1] Results show varying performance across domains and models. (Abstract)
 
`42.` Cheng N, Dong H, Han X, Tan B, Zhu S. Large language models for literature screening in conceptually complex and interdisciplinary reviews. *Aslib Journal of Information Management.* 2026. doi:10.1108/ajim-06-2025-0363 · [Access through your institution](#institutional-link-redacted)
 
> [42.1] Findings: Model performance varied substantially across datasets and models. (Abstract)
 
`43.` Shafqat W, Patterson M, Liss SN. Knowledge Synthesis Review Framework: Task-Level Benchmarking of LLM-Based Systems for Multi-Source Evidence Synthesis. *arXiv.* 2026;abs/2608.12741. doi:10.48550/arxiv.2608.12741
 
> [43.1] Claude Sonnet 4 achieved the highest screening accuracy (82.8%) and GPT-5 the highest recall (91.8%) at the expense of lower specificity. (Abstract)
 
`44.` Pournik O, Watts E, Richards E, et al. A Hybrid Delphi-Inspired Expert–LLM Workflow for Efficient Evidence Screening in Systematic Reviews. *Studies in health technology and informatics.* 2026;336:670-674. doi:10.3233/shti260255
 
> [44.1] The workflow achieved 96% concordance (κ = 0.91) with human reviewers, with only one false exclusion, and reduced manual screening time by approximately 70%. (Abstract)
 
`45.` Belenki D, Astanin A, Baaken D, et al. Cost-Efficient Large Language Model-Assisted Title and Abstract Screening for Systematic Reviews: Method Evaluation and Validation. *Research Square.* 2026. doi:10.21203/rs.3.rs-10909832/v1
 
> [45.1] The proprietary LLM gpt-4.1-mini embedded in a few-shot workflow with PECOS-wise reasoning, reached a pooled sensitivity of 96.4% (95% CI: 94.8%–97.6%) with a workload reduction of 80.4% (95% CI: 63.7%–90.5%) at an approximate batch API cost of $1.0 per 1,000 records. (Abstract)
 
`46.` Xu S, Zhao Z, Liu X, Meng X. A comparative study of screening performance between abstrackr and GPT models: Systematic review and contextual analysis. *BMC Medical Informatics and Decision Making.* 2025;25:293-293. doi:10.1186/s12911-025-03138-w · [Access through your institution](#institutional-link-redacted)
 
> [46.1] Results: GPT models demonstrated superior performance compared to Abstrackr in precision (0.51 vs. 0.21), specificity (0.84 vs. 0.71), and F1 score (0.52 vs. 0.31), reflecting a higher overall efficiency and better balance in screening. (Abstract)
 
`47.` Harasgama S, Pearce H, Appel C, et al. Artificial Intelligence Tools for Automating Evidence Synthesis: Scoping Review. *Journal of Medical Internet Research.* 2026;28:e81597-e81597. doi:10.2196/81597 · [Access through your institution](#institutional-link-redacted)
 
> [47.1] In addition, 61.7% (n=137) and 26.1% (n=58) studied AI-assisted automation of title and abstract screening and data extraction, respectively, the 2 most intensive stages and, therefore, amenable to automation. (Abstract)
 
`48.` Adam GP, Davies MC, George J, et al. Machine Learning Tools To (Semi-)Automate Evidence Synthesis: A Rapid Review and Evidence Map. 2025. doi:10.23970/ahrqepcwhitepapermachine2
 
> [48.1] Abstract screening tools also showed promising, though variable, results, achieving a median recall of 85% for fully automated screening using zero-shot models; 97% for semi-automated models with a median 51% reduction in screening burden. (Abstract)
 
`49.` Adel A, Alani NHS. Can generative AI reliably synthesise literature? exploring hallucination issues in ChatGPT. *AI & Society.* 2025;40:6799-6812. doi:10.1007/s00146-025-02406-7 · [Access through your institution](#institutional-link-redacted)
 
> [49.1] In structured domains such as clinical research, title and abstract screening sensitivity ranged from 80.6% to 96.2%, while precision dropped as low as 4.6% in more interpretive tasks. (Abstract)
 
`50.` Huotala A, Kuutila M, Ralph P, Mäntylä M. The Promise and Challenges of Using LLMs to Accelerate the Screening Process of Systematic Reviews. *International Conference on Evaluation and Assessment in Software Engineering (EASE).* 2024. doi:10.1145/3661167.3661172
 
> [50.1] Some LLM and prompt combinations perform as well as human screeners in the screening tasks. (Abstract)
 
`51.` Mäntylä M, Matsubara P, Felizardo KR, et al. Understanding LLMs in Title-Abstract Screening: From Disagreements to Recommendations. *Lecture notes in computer science.* 2026;abs/2606.17588:226-242. doi:10.1007/978-3-032-36587-3_16
 
> [51.1] For each SR, papers were screened independently by human experts and LLMs in zero-shot mode, resulting in Kappa values ranging from 0.52 to 0.77. (Abstract)
 
`52.` Zabaleta M, Lin B. SciLitBench: Benchmark and Design Principles for LLM-Powered Systematic Literature Reviews. *arXiv.* 2026;abs/2609.05505. doi:10.48550/arxiv.2609.05505
 
> [52.1] Across 22 open-weight LLMs from six model families, explicit inclusion and exclusion criteria improve title and abstract screening $F_2$ by 28.8\%, while researcher-authored rationales improve full-text screening by 15\%. (Abstract)
