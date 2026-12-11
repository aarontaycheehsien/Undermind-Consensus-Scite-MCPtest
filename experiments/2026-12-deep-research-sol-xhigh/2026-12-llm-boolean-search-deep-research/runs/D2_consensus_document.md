# How well do large language models (LLMs) work to generate Boolean search…

**Question:** How well do large language models (LLMs) work to generate Boolean search strategies for evidence synthesis? Identify studies that empirically evaluate LLMs generating or refining Boolean database search strategies for systematic reviews, scoping reviews, rapid reviews, meta-analyses or other evidence syntheses, for example by comparing LLM-generated strategies with those of expert searchers or information specialists or with published strategies, and measuring recall (sensitivity), precision, number of records retrieved, retrieval of known included studies, errors in syntax or controlled vocabulary, or quality ratings such as PRESS. Also identify systematic reviews, scoping reviews and meta-analyses of such evaluations. Only include papers that report empirical research on LLM-generated Boolean search strategies for evidence synthesis, or that are systematic reviews, scoping reviews or meta-analyses on this topic; exclude commentaries, editorials and narrative reviews. Include relevant studies regardless of whether results favour LLMs or human searchers. Provide a ranked list of relevant papers, most relevant first, with titles and DOIs where available, and summarise the evidence. Aim for at least 20 relevant papers if available, and list every relevant paper you find; do not pad with irrelevant papers.

# LLMs and **Boolean Search** for Evidence Synthesis

Large language models **can help generate Boolean search strategies**, but current evidence shows that general prompting usually underperforms expert searchers on the most important metric for evidence synthesis—high recall—while newer trained, retrieval-aware, or human-in-the-loop systems are improving and in some cases approach usable performance.

## Large Language Models for Boolean Search Effectiveness

| Evidence Strength | Claim |
|---|---|
| Evidence strength: Strong (8/10) | **Prompted general-purpose LLMs usually trade recall for precision** when generating Boolean queries for systematic-review searching, so they are more plausible for scoping or rapid-review style use than for exhaustive systematic review search [[1.1]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.2]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[2.1]](https://consensus.app/papers/autobool-an-reinforcementlearning-trained-llm-for/w:2551a88b-265c-4319-9eb4-ce19a9e6604a/) |
| Evidence strength: Strong (8/10) | **Human oversight remains necessary** because LLM strategies often show syntax, controlled-vocabulary, reproducibility, or coverage problems even when they retrieve some relevant studies [[3.1]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) [[4.1]](https://consensus.app/papers/walz-human-vs-machine-in-medical-search-strategy/w:9fdaa152-b478-4d7e-98c1-479ab322f674/) [[5.1]](https://consensus.app/papers/parisi-sutton-the-role-of-chatgpt-in-developing-systematic/w:03a294c3-5f24-47a7-8e6a-04586e34f7ca/) [[6.1]](https://consensus.app/papers/clark-barton-generative-artificial-intelligence-use-in-evidence/w:182a3495-3275-4bc4-8fee-284218d3756b/) |
| Evidence strength: Moderate (6/10) | **Specialized or trained systems outperform naive prompting** and sometimes approach expert-authored queries, but results depend strongly on model choice, prompt design, gold-standard definition, and database setting [[7.1]](https://consensus.app/papers/wang-scells-autobool-reinforcementlearned-llm-for-effective/w:871cff4a-7dd1-4e9b-a842-6b6832fb884c/) [[8.1]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[9.1]](https://consensus.app/papers/wang-cao-accelerating-clinical-evidence-synthesis-with/w:7ff94013-5606-4e8e-900a-0078c8c79135/) [[2.2]](https://consensus.app/papers/autobool-an-reinforcementlearning-trained-llm-for/w:2551a88b-265c-4319-9eb4-ce19a9e6604a/) |

**Figure 1:** Evidence strength for major conclusions on Boolean search generation

## Research Trajectory

This timeline tracks evaluations of LLM-generated Boolean search for evidence synthesis.

- **May 2019**
  - 1 paper: [[10]](https://consensus.app/papers/scells-zuccon-automatic-boolean-query-refinement-for-systematic/w:f230e795-fe9e-4bd4-94a8-2ccdf976f87b/)
- **Apr 2020**
  - 1 paper: [[11]](https://consensus.app/papers/scells-zuccon-automatic-boolean-query-formulation-for-systematic/w:64470394-0bf6-4e39-b556-3e0b375e1d41/)
- **Oct 2020**
  - 1 paper: [[12]](https://consensus.app/papers/alharbi-stevenson-refining-boolean-queries-to-identify-relevant/w:98d0dfe8-2c33-488c-bdab-cac04d29d52f/)
- **Jun 2022**
  - 1 paper: [[13]](https://consensus.app/papers/badami-benatallah-systematic-literature-review-search-query/w:8ff8e448-ed31-4d43-ab8a-ca896ebf566f/)
- **Oct 2022**
  - 1 paper: [[14]](https://consensus.app/papers/wang-scells-automated-mesh-term-suggestion-for-effective-query/w:ff2418dd-13f6-4261-8e13-896fa401dd5c/)
- **Jun 2023**
  - 1 paper: [[15]](https://consensus.app/papers/badami-benatallah-adaptive-search-query-generation-and-refinement-in/w:883c7604-8877-42c2-90c3-478bbc3c9aa9/)
- **Jul 2023**
  - 1 paper: [[1]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/)
- **Jan 2024**
  - 1 paper: [[16]](https://consensus.app/papers/budau-ensan-fully-automated-scholarly-search-for-biomedical/w:dd4cac0a-e722-4ad0-b81d-3611ef78628b/)
- **Jun 2024**
  - 1 paper: [[5]](https://consensus.app/papers/parisi-sutton-the-role-of-chatgpt-in-developing-systematic/w:03a294c3-5f24-47a7-8e6a-04586e34f7ca/)
- **Jul 2024**
  - 3 papers: [[17]](https://consensus.app/papers/chen-feng-exploring-the-use-of-generative-artificial/w:45f60201-3c8c-49b8-a96a-310258b9016f/) [[18]](https://consensus.app/papers/spillias-tuohy-humanai-collaboration-to-identify-literature-for/w:4ee6296a-82af-48ee-9ffb-9957146e0dfa/) [[19]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/)
- **Dec 2024**
  - 1 paper: [[20]](https://consensus.app/papers/reed-barnett-assessing-the-quality-of-biomedical-boolean-search/w:71e4dd2b-8dd2-4d3c-b292-6a0d8c5d39b2/)
- **Apr 2025**
  - 1 paper: [[6]](https://consensus.app/papers/clark-barton-generative-artificial-intelligence-use-in-evidence/w:182a3495-3275-4bc4-8fee-284218d3756b/)
- **Jul 2025**
  - 1 paper: [[8]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/)
- **Aug 2025**
  - 1 paper: [[9]](https://consensus.app/papers/wang-cao-accelerating-clinical-evidence-synthesis-with/w:7ff94013-5606-4e8e-900a-0078c8c79135/)
- **Nov 2025**
  - 1 paper: [[2]](https://consensus.app/papers/autobool-an-reinforcementlearning-trained-llm-for/w:2551a88b-265c-4319-9eb4-ce19a9e6604a/)
- **Dec 2025**
  - 2 papers: [[3]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) [[4]](https://consensus.app/papers/walz-human-vs-machine-in-medical-search-strategy/w:9fdaa152-b478-4d7e-98c1-479ab322f674/)
- **Jan 2026**
  - 1 paper: [[7]](https://consensus.app/papers/wang-scells-autobool-reinforcementlearned-llm-for-effective/w:871cff4a-7dd1-4e9b-a842-6b6832fb884c/)
**Figure 2:** Timeline of studies on LLM Boolean search strategies

The arc moves from pre-LLM automatic Boolean refinement, to 2023–2024 prompt-based ChatGPT comparisons, to 2025–2026 systems that fine-tune, constrain, or optimize models directly for retrieval performance. The main pattern is not steady replacement of experts, but increasing specialization to recover recall that naive prompting loses [[12.1]](https://consensus.app/papers/alharbi-stevenson-refining-boolean-queries-to-identify-relevant/w:98d0dfe8-2c33-488c-bdab-cac04d29d52f/) [[1.1]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[7.1]](https://consensus.app/papers/wang-scells-autobool-reinforcementlearned-llm-for-effective/w:871cff4a-7dd1-4e9b-a842-6b6832fb884c/).

## Pre-2023 Baseline

Before generative LLMs, automated Boolean search work already showed that query refinement can improve both recall and precision relative to original review strategies, and can reduce screening burden substantially [[12.1]](https://consensus.app/papers/alharbi-stevenson-refining-boolean-queries-to-identify-relevant/w:98d0dfe8-2c33-488c-bdab-cac04d29d52f/) [[12.2]](https://consensus.app/papers/alharbi-stevenson-refining-boolean-queries-to-identify-relevant/w:98d0dfe8-2c33-488c-bdab-cac04d29d52f/) [[10.1]](https://consensus.app/papers/scells-zuccon-automatic-boolean-query-refinement-for-systematic/w:f230e795-fe9e-4bd4-94a8-2ccdf976f87b/). Automatic query formulation and MeSH suggestion were framed as aids for information specialists, not replacements, and targeted structured Boolean logic directly [[11.1]](https://consensus.app/papers/scells-zuccon-automatic-boolean-query-formulation-for-systematic/w:64470394-0bf6-4e39-b556-3e0b375e1d41/) [[11.2]](https://consensus.app/papers/scells-zuccon-automatic-boolean-query-formulation-for-systematic/w:64470394-0bf6-4e39-b556-3e0b375e1d41/) [[14.1]](https://consensus.app/papers/wang-scells-automated-mesh-term-suggestion-for-effective-query/w:ff2418dd-13f6-4261-8e13-896fa401dd5c/).

Reinforcement-learning refinement pipelines outside the LLM wave also achieved performance comparable to author-written queries on some SLR datasets, showing that retrieval-aware optimization was already a strong direction before ChatGPT-style prompting dominated the area [[15.1]](https://consensus.app/papers/badami-benatallah-adaptive-search-query-generation-and-refinement-in/w:883c7604-8877-42c2-90c3-478bbc3c9aa9/) [[13.1]](https://consensus.app/papers/badami-benatallah-systematic-literature-review-search-query/w:8ff8e448-ed31-4d43-ab8a-ca896ebf566f/).

## 2023–2024 Prompting Phase

The first widely cited direct benchmark found ChatGPT could generate effective Boolean queries with **high precision but lower recall**, explicitly warning that this trade-off is risky for comprehensive systematic reviews [[1.1]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.3]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/). Follow-on case studies and librarian comparisons broadly agreed: ChatGPT could help brainstorm terms or create a starting structure, but often omitted synonyms, mishandled MeSH, or produced unstable search strings [[17.1]](https://consensus.app/papers/chen-feng-exploring-the-use-of-generative-artificial/w:45f60201-3c8c-49b8-a96a-310258b9016f/) [[18.1]](https://consensus.app/papers/spillias-tuohy-humanai-collaboration-to-identify-literature-for/w:4ee6296a-82af-48ee-9ffb-9957146e0dfa/) [[20.1]](https://consensus.app/papers/reed-barnett-assessing-the-quality-of-biomedical-boolean-search/w:71e4dd2b-8dd2-4d3c-b292-6a0d8c5d39b2/) [[20.2]](https://consensus.app/papers/reed-barnett-assessing-the-quality-of-biomedical-boolean-search/w:71e4dd2b-8dd2-4d3c-b292-6a0d8c5d39b2/).

A stronger 2024 benchmark, the literature search sandbox, fine-tuned Mistral on over 10,000 PROSPERO queries and evaluated 57 reviews, reporting median sensitivity of 85% but a high number needed to read of 1206 citations, while interviewed librarians still judged the tool unready for unsupervised workflow integration [[19.1]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/) [[19.2]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/) [[19.3]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/). Around the same time, a fully automated PubMed benchmark on COVID-19 reviews reported a ChatGPT-based method that beat other automated baselines and sometimes manual queries on early-ranking metrics, yet still lagged manual queries on Recall@1000, again exposing the high-recall ceiling problem [[16.1]](https://consensus.app/papers/budau-ensan-fully-automated-scholarly-search-for-biomedical/w:dd4cac0a-e722-4ad0-b81d-3611ef78628b/) [[16.2]](https://consensus.app/papers/budau-ensan-fully-automated-scholarly-search-for-biomedical/w:dd4cac0a-e722-4ad0-b81d-3611ef78628b/) [[16.3]](https://consensus.app/papers/budau-ensan-fully-automated-scholarly-search-for-biomedical/w:dd4cac0a-e722-4ad0-b81d-3611ef78628b/).

## 2025–2026 Specialization

Later studies increasingly constrained or optimized models for retrieval rather than free-form prompting. Reassessments found that performance varied strongly by model and prompt, that guided formulation improved with good seed studies, and that refinement often raised precision while lowering recall [[8.1]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[8.2]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[8.3]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/). Reproducibility work likewise concluded that reliability and generalizability depend heavily on implementation details, not just model family [[21.1]](https://consensus.app/papers/staudinger-kusa-a-reproducibility-and-generalizability-study-of/w:ed137fa1-310b-43a5-9c54-b82d39599189/) [[21.2]](https://consensus.app/papers/staudinger-kusa-a-reproducibility-and-generalizability-study-of/w:ed137fa1-310b-43a5-9c54-b82d39599189/) [[21.3]](https://consensus.app/papers/staudinger-kusa-a-reproducibility-and-generalizability-study-of/w:ed137fa1-310b-43a5-9c54-b82d39599189/).

Retrieval-optimized systems produced the biggest gains. AutoBool used reinforcement learning over retrieval metrics and outperformed zero-shot and few-shot prompting while approaching expert-authored effectiveness with 10–16 times fewer retrieved documents [[7.1]](https://consensus.app/papers/wang-scells-autobool-reinforcementlearned-llm-for-effective/w:871cff4a-7dd1-4e9b-a842-6b6832fb884c/) [[7.2]](https://consensus.app/papers/wang-scells-autobool-reinforcementlearned-llm-for-effective/w:871cff4a-7dd1-4e9b-a842-6b6832fb884c/) [[2.3]](https://consensus.app/papers/autobool-an-reinforcementlearning-trained-llm-for/w:2551a88b-265c-4319-9eb4-ce19a9e6604a/). MedRAGent combined LLMs with the official MeSH database and reported recall of 0.8308 with very low precision, showing that recall can be pushed up when systems are grounded to database vocabularies, though screening burden remains substantial [[22.1]](https://consensus.app/papers/chen-liu-medragent-an-automatic-literature-retrieval-and/w:03b1676f-46a5-42f0-94ed-9971095aeb1f/) [[22.2]](https://consensus.app/papers/chen-liu-medragent-an-automatic-literature-retrieval-and/w:03b1676f-46a5-42f0-94ed-9971095aeb1f/) [[23.1]](https://consensus.app/papers/chen-liu-medragent-an-automatic-literature-retrieval-and/w:b196b9cd-b892-4219-973a-14a77eab469a/). TrialMind similarly reported search recall of 0.711–0.834, far above its simplified human baseline, but that comparator was not an expert librarian gold standard, so the result supports feasibility more than outright superiority to professional searching [[9.2]](https://consensus.app/papers/wang-cao-accelerating-clinical-evidence-synthesis-with/w:7ff94013-5606-4e8e-900a-0078c8c79135/) [[9.1]](https://consensus.app/papers/wang-cao-accelerating-clinical-evidence-synthesis-with/w:7ff94013-5606-4e8e-900a-0078c8c79135/) [[24.1]](https://consensus.app/papers/li-jiang-streamlining-evidence-based-clinical/w:c28e167e-f1c7-4a64-9255-2ec34cfe4545/).

## What the Primary Evaluations Show

Across direct human-versus-LLM comparisons, expert or published search strategies usually remain more sensitive. In anesthesiology, original published strings had a 65% median retrieval rate versus 24% for a structured “Meta-Analysis Librarian” prompt and 6% for ChatGPT-4o [[25.1]](https://consensus.app/papers/cassai-dost-evaluating-the-utility-of-large-language-models-in/w:e5cd0670-6f47-40a3-84f1-01c1950d136c/) [[25.2]](https://consensus.app/papers/cassai-dost-evaluating-the-utility-of-large-language-models-in/w:e5cd0670-6f47-40a3-84f1-01c1950d136c/). In a Korean comparison using a 139-study gold standard across PubMed, Embase, and Cochrane, the medical librarian achieved the highest sensitivity at 54.7%, ahead of Gemini 2.5 at 49.6% and ChatGPT-5 at 46.8%, with low precision for all groups and persistent syntax and controlled-vocabulary limitations in AI outputs [[3.2]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) [[3.3]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) [[3.4]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) [[3.5]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) [[3.1]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/).

PRESS-style and qualitative evaluations converge on the same weaknesses. ChatGPT-4 tended to outperform ChatGPT-3.5 on PRESS-based assessments and MeSH inclusion, especially after prompt refinement [[26.1]](https://consensus.app/papers/yu-kincaide-an-empirical-study-evaluating-chatgpt-s/w:c978ae0f-ab19-4d78-84aa-45a8b9bd5769/) [[26.2]](https://consensus.app/papers/yu-kincaide-an-empirical-study-evaluating-chatgpt-s/w:c978ae0f-ab19-4d78-84aa-45a8b9bd5769/). But independent comparisons still found substantial weaknesses in subject-heading choice and text-word selection even when syntax and Boolean operators were mostly correct [[4.2]](https://consensus.app/papers/walz-human-vs-machine-in-medical-search-strategy/w:9fdaa152-b478-4d7e-98c1-479ab322f674/) [[4.1]](https://consensus.app/papers/walz-human-vs-machine-in-medical-search-strategy/w:9fdaa152-b478-4d7e-98c1-479ab322f674/). Several studies also observed variability across prompt styles and runs, with no prompt engineering method consistently producing fully correct PubMed-ready Boolean queries [[27.1]](https://consensus.app/papers/gotlib-cieślak-evidencebased-advanced-prompt-engineeringin/w:b662c4fe-3da5-4752-9f34-56012c192ab5/) [[27.2]](https://consensus.app/papers/gotlib-cieślak-evidencebased-advanced-prompt-engineeringin/w:b662c4fe-3da5-4752-9f34-56012c192ab5/) [[28.1]](https://consensus.app/papers/jesus-segundo-uso-do-chatgpt-em-revisões-sistemáticas-da/w:2feef220-ce16-47dc-be8d-9d9c737d2435/).

Other empirical studies show a mixed middle ground rather than a simple failure story. A custom chatbot evaluated on 50 Cochrane reviews identified a median 67.4% of included studies, rising to 72.0% for indexed studies, which is useful as a first-pass draft but below expert standards [[29.1]](https://consensus.app/papers/tam-tung-development-and-evaluation-of-a-generative-ai/w:124fb1fb-2ae8-4764-92cd-56883591638a/) [[29.2]](https://consensus.app/papers/tam-tung-development-and-evaluation-of-a-generative-ai/w:124fb1fb-2ae8-4764-92cd-56883591638a/) [[29.3]](https://consensus.app/papers/tam-tung-development-and-evaluation-of-a-generative-ai/w:124fb1fb-2ae8-4764-92cd-56883591638a/) [[29.4]](https://consensus.app/papers/tam-tung-development-and-evaluation-of-a-generative-ai/w:124fb1fb-2ae8-4764-92cd-56883591638a/). In orthopedics, ChatGPT-designed searches captured a median 91% of articles from published reviews before screening, though downstream full-text selection degraded markedly [[30.1]](https://consensus.app/papers/yao-lopez-evaluation-of-a-popular-large-language-model-in/w:81edd902-3144-412f-8613-2eaa50f58154/) [[30.2]](https://consensus.app/papers/yao-lopez-evaluation-of-a-popular-large-language-model-in/w:81edd902-3144-412f-8613-2eaa50f58154/). In one mHealth review, ChatGPT-generated terms yielded more included studies than human-generated terms, but lower precision and lower percentage relevance [[31.1]](https://consensus.app/papers/ruksakulpiwat-phianhasin-assessing-the-efficacy-of-chatgpt-versus-human/w:973b85e9-7008-46ea-a6d5-7a86c9772b38/) [[31.2]](https://consensus.app/papers/ruksakulpiwat-phianhasin-assessing-the-efficacy-of-chatgpt-versus-human/w:973b85e9-7008-46ea-a6d5-7a86c9772b38/) [[31.3]](https://consensus.app/papers/ruksakulpiwat-phianhasin-assessing-the-efficacy-of-chatgpt-versus-human/w:973b85e9-7008-46ea-a6d5-7a86c9772b38/).

### Key Figures

The most informative figures show why the field remains divided: early prompt-based performance is highly variable, seed choice matters, and newer retrieval-optimized systems try to stabilize those swings rather than simply make longer queries [[8.1]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[8.3]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[7.2]](https://consensus.app/papers/wang-scells-autobool-reinforcementlearned-llm-for-effective/w:871cff4a-7dd1-4e9b-a842-6b6832fb884c/). Together they show that the core technical problem is not merely generating Boolean syntax, but generating queries that sustain systematic-review-level recall across topics.

Topic-by-topic variability boxplot for effectiveness of using different seed studies for guided prompt query formulation. [[1]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/)

*How to read: Each box summarizes effectiveness for one topic when different seed studies are used in guided prompting. Compare the spread across boxes to judge how sensitive results are to seed choice.*
**Figure 3:** Variability from different seed studies in guided prompting

Recall variability of formulated Boolean queries using prompts p3 and p4 for the Seed collection. [[8]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/)

*How to read: The figure compares recall distributions for formulated Boolean queries under two prompt designs across the Seed collection. Wider spread indicates greater instability across review topics.*
**Figure 4:** Recall variability across prompt designs and review topics

Used PubMed search fields per Boolean query. Red line denotes average for the expert-crafted Boolean queries. [[21]](https://consensus.app/papers/staudinger-kusa-a-reproducibility-and-generalizability-study-of/w:ed137fa1-310b-43a5-9c54-b82d39599189/)

*How to read: The plot shows how many PubMed search fields LLM-generated queries use versus expert queries. The reference line marks the expert average.*
**Figure 5:** PubMed field usage in LLM and expert queries

## Ranked Relevant Papers

Most relevant first, with duplicates and clearly ineligible commentary-style pieces removed.

| Rank | Paper | Type | Main evaluation focus | DOI |
|---|---|---|---|---|
| 1 | Can ChatGPT Write a Good Boolean Query for Systematic Review Literature Search? | Primary study | Precision-recall benchmark for ChatGPT Boolean generation | 10.1145/3539618.3591703 |
| 2 | Literature search sandbox: a large language model that generates search queries for systematic reviews | Primary study | Fine-tuned model; sensitivity, NNR, librarian interviews | 10.1093/jamiaopen/ooae098 |
| 3 | Reassessing Large Language Model Boolean Query Generation for Systematic Reviews | Primary study | Reproduction, prompt design, seed-guided generation/refinement | 10.1145/3726302.3730329 |
| 4 | A Reproducibility and Generalizability Study of Large Language Models for Query Generation | Primary study | Reproducibility across GPT and open-source models | 10.1145/3673791.3698432 |
| 5 | AutoBool: Reinforcement-Learned LLM for Effective Automatic Systematic Reviews Boolean Query Generation | Primary study | RL-trained Boolean generation vs prompting and experts | 10.18653/v1/2026.eacl-long.68 |
| 6 | Fully Automated Scholarly Search for Biomedical Systematic Literature Reviews | Primary study | ChatGPT-based Boolean generation benchmark on FASS-BSLR | 10.1109/access.2024.3405529 |
| 7 | Accelerating clinical evidence synthesis with large language models | Primary study | End-to-end system with high-recall search component | 10.1038/s41746-025-01840-7 |
| 8 | MedRAGent: An Automatic Literature Retrieval and Screening System Utilizing Large Language Models with Retrieval-Augmented Generation | Primary study | RAG+MeSH Boolean construction recall/precision | 10.1101/2025.09.18.25335860 |
| 9 | Chained Prompting for Better Systematic Review Search Strategies | Primary study | Multi-step prompt pipeline; average recall 0.9 on subset | 10.1109/fllm67465.2025.11391048 |
| 10 | Empowering open medium-sized generative language models for effective structured search in biomedical systematic reviews | Primary study | Fine-tuned BioGPT/BioT5 on Boolean generation | 10.1016/j.ijmedinf.2026.106463 |
| 11 | Development and Evaluation of a Generative AI Chatbot for Database Searching in Systematic Review | Primary study | 50 Cochrane reviews; included-study retrieval in PubMed/Embase | 10.1111/jnu.70076 |
| 12 | Evaluating the utility of large language models in generating search strings for systematic reviews in anesthesiology | Primary study | LLM vs original published search strings | 10.1136/rapm-2024-106231 |
| 13 | Quality Evaluation of Generative AI–Based Search Strategies in Systematic Reviews and Comparison of Search Performance with Human Expert (Medical Librarian) | Primary study | PRESS, sensitivity, precision vs librarian | 10.69528/jkmla.2025.52.1.28 |
| 14 | Human vs. machine in medical search strategy development: a comparative evaluation of ChatGPT-4.1 | Primary study | PRESS-based expert comparison | 10.32384/jeahil21697 |
| 15 | An Empirical Study Evaluating ChatGPT’s Performance in Generating Search Strategies for Systematic Reviews | Primary study | PRESS comparison of ChatGPT-3.5 vs 4 | 10.1002/pra2.1039 |
| 16 | Ability of ChatGPT to Generate Systematic Review Search Strategies Compared to a Published Search Strategy | Primary study | Medline comparison to published strategy | 10.1080/02763869.2025.2537075 |
| 17 | Assessing the Quality of Biomedical Boolean Search Strings Generated by Prompted and Unprompted Models Using ChatGPT: A Pilot Study | Primary study | Published-vs-AI retrieval overlap; prompting effects | 10.1080/02763869.2024.2440848 |
| 18 | Evaluating Large Language Models for Query Refinement in Systematic Review Retrieval of Traditional Chinese Medicine | Primary study | Multi-database query refinement vs manual queries | 10.2174/0115748936492177260915061800 |
| 19 | Enhancing search strategies for systematic reviews on drug harms | Primary study | Error detection and omitted keyword generation | 10.1016/j.compbiomed.2025.110464 |
| 20 | Exploring the use of generative artificial intelligence in systematic searching: A comparative case study of a human librarian, ChatGPT-4 and ChatGPT-4 Turbo | Primary study | Search-term and retrieval comparison | 10.1177/03400352241263532 |
| 21 | Assessing the Efficacy of ChatGPT Versus Human Researchers in Identifying Relevant Studies on mHealth Interventions... | Primary study | Human vs ChatGPT search terms and relevant-study identification | 10.2196/51526 |
| 22 | Evaluation of a Popular Large Language Model in Orthopedic Literature Review | Primary study | Retrieval against published reviews | 10.22038/abjs.2025.84896.3874 |
| 23 | Chatbots for conducting systematic reviews in pediatric dentistry | Primary study | Search query development across eight databases | 10.1016/j.jdent.2025.105733 |
| 24 | Comparing Manual and ChatGPT Deep Research on Systematic Search and Selection in the PubMed Database on the Topic of Dental Implantology | Primary study | Manual vs ChatGPT deep research sensitivity/specificity | 10.1155/ijod/2677641 |
| 25 | PICOT questions and search strategies formulation: A novel approach using artificial intelligence automation | Primary study | LLM vs expert search strategies across databases | 10.1111/jnu.13036 |
| 26 | Evidence-based advanced prompt engineering in nursing research: quality analysis of ChatGPT-generated Boolean search query | Primary study | Prompt/model effects on Boolean-query quality | 10.12923/pielxxiw-2025-0002 |
| 27 | Comparing LLMs and Proposing an ML-Based Approach for Search String Generation in Systematic Literature Reviews | Primary study | LLaMA/Mistral/Gemma on real-world SLR benchmark | 10.5753/sbes.2025.11612 |
| 28 | A Collection of Systematic Reviews in Computer Science | Primary/resource paper with baseline evaluation | Cross-domain benchmark exposing zero-shot limitations | 10.48550/arxiv.2604.16330 |
| 29 | Leveraging prompt-driven generative AI for systematic reviews in digital psychiatry | Primary study | Stage-matched evaluation including search strategy development | 10.1371/journal.pdig.0001666 |
| 30 | AI-assisted search strategy construction with step-by-step instructions to execute and manage searches across major databases | Primary study | Pilot usability and syntax correctness | 10.1080/02763869.2025.2595567 |

**Figure 6:** Ranked empirical and review papers on Boolean search generation

## Systematic Reviews and Scoping Reviews

No Boolean-search-specific meta-analysis was identified in the supplied corpus. The secondary evidence is broader evidence-synthesis automation literature, but it still consistently judges **search strategy generation as one of the weakest current uses** of generative AI.

A 2025 systematic review of 19 evidence-synthesis studies reported that, for searching, generative AI missed 68% to 96% of relevant studies, with a median miss rate of 91%, and concluded that evidence does not support unsupervised use [[6.2]](https://consensus.app/papers/clark-barton-generative-artificial-intelligence-use-in-evidence/w:182a3495-3275-4bc4-8fee-284218d3756b/) [[6.3]](https://consensus.app/papers/clark-barton-generative-artificial-intelligence-use-in-evidence/w:182a3495-3275-4bc4-8fee-284218d3756b/) [[6.1]](https://consensus.app/papers/clark-barton-generative-artificial-intelligence-use-in-evidence/w:182a3495-3275-4bc4-8fee-284218d3756b/). A broader scoping review of 37 LLM studies in health research found mixed overall conclusions, with literature search the most frequent LLM-supported step but validated applications often still lacking [[32.1]](https://consensus.app/papers/lieberum-toews-large-language-models-for-conducting-systematic/w:e837022d-1060-4b77-9fca-995f508c1546/) [[32.2]](https://consensus.app/papers/lieberum-toews-large-language-models-for-conducting-systematic/w:e837022d-1060-4b77-9fca-995f508c1546/) [[32.3]](https://consensus.app/papers/lieberum-toews-large-language-models-for-conducting-systematic/w:e837022d-1060-4b77-9fca-995f508c1546/) [[32.4]](https://consensus.app/papers/lieberum-toews-large-language-models-for-conducting-systematic/w:e837022d-1060-4b77-9fca-995f508c1546/). Another systematic review of 30 experimental studies judged generative AI promising for PICO formulation and extraction, but not reliable enough for literature search and study selection because of inconsistency and irrelevant retrieval [[33.1]](https://consensus.app/papers/rashid-yi-role-of-generative-artificial-intelligence-in/w:ed837e5b-7d8d-42a6-85ec-3bfb4ca390e4/) [[33.2]](https://consensus.app/papers/rashid-yi-role-of-generative-artificial-intelligence-in/w:ed837e5b-7d8d-42a6-85ec-3bfb4ca390e4/) [[33.3]](https://consensus.app/papers/rashid-yi-role-of-generative-artificial-intelligence-in/w:ed837e5b-7d8d-42a6-85ec-3bfb4ca390e4/).

Living reviews and evidence maps agree that search automation remains the lowest-performing evidence-synthesis stage relative to screening. One living rapid review reported median recall of only 17% for search automation tools, though human-in-the-loop use improved performance [[34.1]](https://consensus.app/papers/adam-davies-artificial-intelligence-tools-for-evidence/w:19ee07bd-1d91-4095-8d18-d64a51b2e6d6/) [[34.2]](https://consensus.app/papers/adam-davies-artificial-intelligence-tools-for-evidence/w:19ee07bd-1d91-4095-8d18-d64a51b2e6d6/) [[34.3]](https://consensus.app/papers/adam-davies-artificial-intelligence-tools-for-evidence/w:19ee07bd-1d91-4095-8d18-d64a51b2e6d6/). A related AHRQ evidence map reported similarly poor search performance, with median recall 14% and median precision 0.09 [[35.1]](https://consensus.app/papers/adam-davies-machine-learning-tools-to-semiautomate-evidence/w:924230eb-4d7d-49cd-9076-1ac68ab968a1/) [[35.2]](https://consensus.app/papers/adam-davies-machine-learning-tools-to-semiautomate-evidence/w:924230eb-4d7d-49cd-9076-1ac68ab968a1/). Even library-focused syntheses conclude that current GenAI search strategy tools work best as copilots for drafting and term expansion rather than replacements for librarians or information specialists [[36.1]](https://consensus.app/papers/picalho-nascimento-use-of-generative-artificial-intelligence-in/w:33750ed6-728b-466b-99c6-10d492ca4921/) [[36.2]](https://consensus.app/papers/picalho-nascimento-use-of-generative-artificial-intelligence-in/w:33750ed6-728b-466b-99c6-10d492ca4921/) [[36.3]](https://consensus.app/papers/picalho-nascimento-use-of-generative-artificial-intelligence-in/w:33750ed6-728b-466b-99c6-10d492ca4921/).

## Bottom Line

The evidence on LLM-generated Boolean search strategies for evidence synthesis is now substantial enough to answer the question clearly: **naive prompting is usually not good enough for comprehensive systematic-review searching**, chiefly because recall is too low and controlled-vocabulary or syntax errors remain common [[1.1]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[3.4]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) [[37.1]](https://consensus.app/papers/bencze-sokolowski-comparing-manual-and-chatgpt-deep-research-on/w:75b939bc-68e5-462d-a10e-7eb0b28e4636/). The most important shift is that **retrieval-optimized, vocabulary-grounded, or fine-tuned systems are starting to recover recall and reduce document burden**, making LLMs more credible as assistive search tools than they were in 2023 [[7.1]](https://consensus.app/papers/wang-scells-autobool-reinforcementlearned-llm-for-effective/w:871cff4a-7dd1-4e9b-a842-6b6832fb884c/) [[22.2]](https://consensus.app/papers/chen-liu-medragent-an-automatic-literature-retrieval-and/w:03b1676f-46a5-42f0-94ed-9971095aeb1f/) [[38.1]](https://consensus.app/papers/budau-finney-empowering-open-mediumsized-generative-language/w:419a6a79-b83d-493a-bd44-ffd07009a981/). The biggest open question is whether these gains will generalize across topics, databases, and truly expert gold standards, rather than only within benchmark-specific or partially simplified evaluation settings [[8.4]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[39.1]](https://consensus.app/papers/xie-huang-evaluating-large-language-models-for-query/w:6b3c6878-cf92-41cd-b2ae-94d26045eaad/) [[40.1]](https://consensus.app/papers/lai-sousa‐pinto-large-language-models-for-systematic-reviews-were/w:a04ee2c9-3937-45d0-82fc-d25955bc2f35/).
 
_These search results were found and analyzed using Consensus, an AI-powered search engine for research. Try it at https://consensus.app. © 2026 Consensus NLP, Inc. Personal, non-commercial use only; redistribution requires copyright holders’ consent._
 
## References
 
`1.` Wang S, Scells H, Koopman B, Zuccon G. Can ChatGPT Write a Good Boolean Query for Systematic Review Literature Search?. *International ACM SIGIR Conference on Research and Development in Information Retrieval (SIGIR).* 2023. doi:10.1145/3539618.3591703
 
> [1.1] Through a number of extensive experiments on standard test collections for the task, we find that ChatGPT is capable of generating queries that lead to high search precision, although trading-off this for recall. (Body)
 
> [1.2] The ability of ChatGPT to follow complex instructions and generate queries with high precision makes it a valuable tool for researchers conducting systematic reviews, particularly for rapid reviews where time is a constraint and often trading-off higher precision for lower recall is acceptable. (Body)
 
> [1.3] We also identify several caveats in using ChatGPT for this task, highlighting that this technology needs further validation before it is suitable for widespread uptake. (Abstract)
 
`2.` AutoBool: An Reinforcement-Learning trained LLM for Effective Automated Boolean Query Generation for Systematic Reviews. *arXiv.org.* 2025;abs/2602.00005. doi:10.48550/arxiv.2602.00005
 
> [2.1] While conceptually easy to use, prompt-based LLM methods have shown major limitations-often retrieving far fewer relevant studies than expert-crafted queries (low recall), well below the thresholds typically required for systematic reviews (e.g., 10-40% recall instead of 80-90%) Wang et al. (Body)
 
> [2.2] Experiments on our new dataset and two established datasets (CLEF TAR and Seed Collection) show that AutoBool significantly outperforms zero-shot/few-shot prompting and matches or exceeds the effectiveness of much larger GPT-based models (e.g., GPT-4o, O3) using smaller backbones. (Body)
 
> [2.3] It also approaches effectiveness of expert-authored queries while retrieving 10-16 times fewer documents. (Body)
 
`3.` Park HW, Shin DM, Kim NW. Quality Evaluation of Generative AI–Based Search Strategies in Systematic Reviews and Comparison of Search Performance with Human Expert (Medical Librarian). *한국의학도서관협회지.* 2025;52:28-47. doi:10.69528/jkmla.2025.52.1.28 · [Access through your institution]([redacted resolver])
 
> [3.1] As prompt levels advanced, generative AI showed improved structural systematicity in search strategies; however, limitations persisted in the accurate application of database-specific syntax (truncation, field tags) and controlled vocabularies (MeSH/Emtree). (Abstract)
 
> [3.2] Based on the final reference lists of the included reviews, a gold standard comprising a total of 139 studies was constructed. (Abstract)
 
> [3.3] Its performance was evaluated qualitatively using the PRESS 2015 Evidence-Based Guideline Checklist and quantitatively by calculating sensitivity (recall) and precision. (Abstract)
 
> [3.4] In the performance evaluation, the human expert achieved the highest sensitivity (54.7%), followed by Gemini 2.5 (advanced prompt) at 49.6% and ChatGPT-5 (intermediate prompt) at 46.8%. (Abstract)
 
> [3.5] Precision was low (less than 1%) for all groups. (Abstract)
 
`4.` Walz J. Human vs. machine in medical search strategy development: a comparative evaluation of ChatGPT-4.1. *Journal of EAHIL.* 2025;21:18-21. doi:10.32384/jeahil21697 · [Access through your institution]([redacted resolver])
 
> [4.1] Results show that ChatGPT-4.1 can accurately translate research questions and apply Ovid syntax and Boolean operators, but shows considerable weaknesses in subject heading and text word selection. (Abstract)
 
> [4.2] Using two Cochrane Review topics as benchmarks, AI-generated MEDLINE strategies were compared to the expert strategies using PRESS (Peer Review of Electronic Search Strategies) criteria. (Abstract)
 
`5.` Parisi V, Sutton A. The role of ChatGPT in developing systematic literature searches: an evidence summary. *Journal of EAHIL.* 2024;20:30-34. doi:10.32384/jeahil20623 · [Access through your institution]([redacted resolver])
 
> [5.1] At present, limitations outweigh the strengths of ChatGPT for systematic literature searching, caution should be exercised, and human oversight is essential. (Abstract)
 
`6.` Clark JM, Barton B, Albarqouni L, et al. Generative artificial intelligence use in evidence synthesis: A systematic review. *Research Synthesis Methods.* 2025;16:601-619. doi:10.1017/rsm.2025.16 · [Access through your institution]([redacted resolver])
 
> [6.1] Conclusion: Our review shows that the current evidence does not support GenAI use in evidence synthesis without human involvement or oversight. (Abstract)
 
> [6.2] Results: We identified 3,071 unique records, 19 of which were included in our review. (Abstract)
 
> [6.3] When used for (1) searching GenAI missed 68% to 96% (median = 91%) of studies, (2) screening made incorrect inclusion decisions ranging from 0% to 29% (median = 10%); and incorrect exclusion decisions ranging from 1% to 83% (median = 28%), (3) incorrect data extractions ranging from 4% to 31% (median = 14%), (4) incorrect risk-of-bias assessments ranging from 10% to 56% (median = 27%). (Abstract)
 
`7.` Wang S, Scells H, Koopman B, Zuccon G. AutoBool: Reinforcement-Learned LLM for Effective Automatic Systematic Reviews Boolean Query Generation. *Conference of the European Chapter of the Association for Computational Linguistics.* 2026. doi:10.18653/v1/2026.eacl-long.68
 
> [7.1] Experiments on our new dataset and two established datasets (CLEF TAR and Seed Collection) show that AutoBool significantly out-performs zero-shot/few-shot prompting and matches or exceeds the effectiveness of much larger GPT-based models (e.g., GPT-4o, O3) using smaller backbones. (Abstract)
 
> [7.2] It also approaches effectiveness of expert-authored queries while retrieving 10–16 times fewer documents. (Abstract)
 
`8.` Wang S, Scells H, Koopman B, Zuccon G. Reassessing Large Language Model Boolean Query Generation for Systematic Reviews. *International ACM SIGIR Conference on Research and Development in Information Retrieval (SIGIR).* 2025. doi:10.1145/3726302.3730329
 
> [8.1] Our results show that query effectiveness varies significantly across models and prompt designs, with guided query formulation benefiting from well-chosen seed studies. (Abstract)
 
> [8.2] Boolean query refinement improves precision but often reduces recall, especially for smaller models, which require more attempts to generate valid queries. (Conclusion)
 
> [8.3] Additionally, we find that guided formulation benefits from well-chosen seed studies, supporting Wang et al. (Conclusion)
 
> [8.4] Our findings provide a clearer understanding of LLMs' potential in Boolean query generation and highlight the importance of model- and prompt-specific optimisations. (Abstract)
 
`9.` Wang Z, Cao L, Danek BP, Jin Q, Lu Z, Sun J. Accelerating clinical evidence synthesis with large language models. *npj Digital Medicine.* 2025;8:509-509. doi:10.1038/s41746-025-01840-7 · [Access through your institution]([redacted resolver])
 
> [9.1] For study search, it achieves high recall rates (Ours 0.711-0.834 v.s. Human baseline 0.138-0.232). (Abstract)
 
> [9.2] Here, we propose a generative artificial intelligence (AI) pipeline named TrialMind to streamline study search, study screening, and data extraction tasks in SR. (Abstract)
 
`10.` Scells H, Zuccon G, Koopman B. Automatic Boolean Query Refinement for Systematic Review Literature Search. *International World Wide Web Conference (WWW).* 2019. doi:10.1145/3308558.3313544
 
> [10.1] We found that query refinement strategies produced queries that were more effective than the original in terms of six information retrieval evaluation measures. (Abstract)
 
`11.` Scells H, Zuccon G, Koopman B, Clark JM. Automatic Boolean Query Formulation for Systematic Review Literature Search. *International World Wide Web Conference (WWW).* 2020. doi:10.1145/3366423.3380185
 
> [11.1] In this paper, we investigate the possibility of automatically formulating a Boolean query from the systematic review protocol. (Abstract)
 
> [11.2] (ii) it can provide information specialists with an initial query to begin the formulation process, (Abstract)
 
`12.` Alharbi A, Stevenson M. Refining Boolean queries to identify relevant studies for systematic review updates. *Journal of the American Medical Informatics Association.* 2020;27:1658-1666. doi:10.1093/jamia/ocaa148 · [Access through your institution]([redacted resolver])
 
> [12.1] Results: The updated queries were more effective than the ones used for the original review, in terms of both precision and recall. (Abstract)
 
> [12.2] The overall number of documents retrieved was reduced by more than half, while the number of relevant documents found increased by 10.3%. (Abstract)
 
`13.` Badami M, Benatallah B, Báez M. Systematic Literature Review Search Query Refinement Pipeline: Incremental Enrichment and Adaptation. *Lecture notes in computer science.* 2022. doi:10.1007/978-3-031-07472-1_8
 
> [13.1] Empirical evaluations with 10 SLR datasets showed our approach to achieve comparable performance to that of queries manually composed by SLR authors. (Abstract)
 
`14.` Wang S, Scells H, Koopman B, Zuccon G. Automated MeSH term suggestion for effective query formulation in systematic reviews literature search. *Intelligent Systems with Applications.* 2022;16:200141-200141. doi:10.1016/j.iswa.2022.200141 · [Access through your institution]([redacted resolver])
 
> [14.1] Our study contributes an empirical evaluation of several MeSH term suggestion methods. (Abstract)
 
`15.` Badami M, Benatallah B, Báez M. Adaptive search query generation and refinement in systematic literature review. *Information Systems.* 2023;117:102231-102231. doi:10.1016/j.is.2023.102231 · [Access through your institution]([redacted resolver])
 
> [15.1] Empirical evaluations with 10 SLR datasets showed our approach achieves comparable performance to queries manually composed by SLR authors. (Abstract)
 
`16.` Budau L, Ensan F. Fully Automated Scholarly Search for Biomedical Systematic Literature Reviews. *IEEE Access.* 2024;12:83764-83773. doi:10.1109/access.2024.3405529 · [Access through your institution]([redacted resolver])
 
> [16.1] Through different experiments, we illustrate that this model is more effective than basic search models, keyword search over PubMed, and existing methods for crafting Boolean queries using ChatGPT. (Body)
 
> [16.2] We show that the introduced model is even more effective than manual queries in terms of Precision, Recall, NDCG, and MAP at positions 10 and 100, but falls short of the recall that manual queries achieve at position 1000. (Body)
 
> [16.3] We demonstrate that, when three documents are used as seed articles, the introduced model outperforms manual queries in all metrics except Recall@1000, on which its performance is comparable to the performance attained by manual queries. (Body)
 
`17.` Chen XS, Feng Y. Exploring the use of generative artificial intelligence in systematic searching: A comparative case study of a human librarian, ChatGPT-4 and ChatGPT-4 Turbo. *IFLA Journal.* 2024;51:84-93. doi:10.1177/03400352241263532 · [Access through your institution]([redacted resolver])
 
> [17.1] The findings suggest that AI could expand the scope of search terms and queries, automating the more repetitive and formulaic aspects of the systematic-review process, while human expertise remains crucial in refining search terms and ensuring methodological rigor. (Abstract)
 
`18.` Spillias S, Tuohy P, Andreotta M, et al. Human-AI collaboration to identify literature for evidence synthesis. *Cell Reports Sustainability.* 2024;1:100132-100132. doi:10.1016/j.crsus.2024.100132 · [Access through your institution]([redacted resolver])
 
> [18.1] We found that while the AI can be helpful in brainstorming relevant terms and can occasionally provide insight into the structure of a search string, it is unable to provide a useful search string without substantial prompting (at least at the current level of development of ChatGPT). (Discussion)
 
`19.` Adam GP, DeYoung J, Paul A, et al. Literature search sandbox: a large language model that generates search queries for systematic reviews. *JAMIA Open.* 2024;7:ooae098-ooae098. doi:10.1093/jamiaopen/ooae098 · [Access through your institution]([redacted resolver])
 
> [19.1] Materials and Methods: We curated a training dataset of 10 346 SR search queries registered in PROSPERO. (Abstract)
 
> [19.2] Results: The model-generated search queries had median sensitivity of 85% (interquartile range [IQR] 40%-100%) and number needed to read of 1206 citations (IQR 205-5810). (Abstract)
 
> [19.3] The interviews suggested that the models lack both the necessary sensitivity and precision to be used without scrutiny but could be useful for topic scoping or as initial queries to be refined. (Abstract)
 
`20.` Reed R, Barnett DJ. Assessing the Quality of Biomedical Boolean Search Strings Generated by Prompted and Unprompted Models Using ChatGPT: A Pilot Study. *Medical Reference Services Quarterly.* 2024;44:31-40. doi:10.1080/02763869.2024.2440848 · [Access through your institution]([redacted resolver])
 
> [20.1] Their approach resulted in high precision and low recall of literature searches for systematic reviews. (Body)
 
> [20.2] Wang et al. also noted a large number of incorrect MeSH terms when using ChatGPT. (Body)
 
`21.` Staudinger M, Kusa W, Piroi F, Lipani A, Hanbury A. A Reproducibility and Generalizability Study of Large Language Models for Query Generation. *Annual International ACM SIGIR Conference on Research and Development in Information Retrieval in the Asia Pacific Region (SIGIR-AP).* 2024. doi:10.1145/3673791.3698432
 
> [21.1] Our study investigates the replicability and reliability of results achieved using ChatGPT and compares its performance with open-source alternatives like Mistral and Zephyr to provide a more comprehensive analysis of LLMs for query generation. (Abstract)
 
> [21.2] With this pipeline we first assess whether the results obtained using ChatGPT for query generation are reproducible and consistent. (Abstract)
 
> [21.3] Our findings highlight the strengths, limitations, and potential of LLMs in the domain of information retrieval and literature review automation. (Abstract)
 
`22.` Chen Z, Liu T, Mo Y, et al. MedRAGent: An Automatic Literature Retrieval and Screening System Utilizing Large Language Models with Retrieval-Augmented Generation. *medRxiv.* 2025. doi:10.1101/2025.09.18.25335860
 
> [22.1] The system utilizes the official Medical Subject Headings (MeSH) database to construct precise Boolean queries. (Abstract)
 
> [22.2] Results: Our results showed that MedRAGent achieved an overall precision of 0.0271, recall of 0.8308, and F1-score of 0.0525 in Boolean query construction. (Abstract)
 
`23.` Chen Z, Liu T, Mo Y, et al. MedRAGent: An Automatic Literature Retrieval and Screening System Utilizing Large Language Models with Retrieval-Augmented Generation (Preprint). 2025. doi:10.2196/preprints.85051
 
> [23.1] RESULTS: Our results showed that MedRAGent achieved an overall precision of 0.0271, recall of 0.8308, and F1-score of 0.0525 in Boolean query construction. (Abstract)
 
`24.` Li D, Jiang N, Huang K, et al. Streamlining evidence based clinical recommendations with large language models. *npj Digital Medicine.* 2025;8:793-793. doi:10.1038/s41746-025-02273-y · [Access through your institution]([redacted resolver])
 
> [24.1] TrialMind, an LLM-based multi-stage evidence synthesis system, employs a general workflow yet lacks crucial steps such as systematic literature searches, full-text screening, and thorough evidence appraising, thus potentially limiting the quality and automation of its outcomes[51]. (Discussion)
 
`25.` De Cassai A, Dost B, Karapınar YE, et al. Evaluating the utility of large language models in generating search strings for systematic reviews in anesthesiology: a comparative analysis of top-ranked journals. *Regional Anesthesia & Pain Medicine.* 2025;51:554-557. doi:10.1136/rapm-2024-106231 · [Access through your institution]([redacted resolver])
 
> [25.1] Results: Original search strings demonstrated superior performance with a 65% (IQR: 43%-81%) retrieval rate, which was statistically different from both LLM groups in PubMed retrieved studies (p=0.001). (Abstract)
 
> [25.2] The Meta-Analysis Librarian achieved a superior median retrieval rate to ChatGPT 4o (median, (IQR); 24% (13%-38%) vs 6% (0%-14%), respectively). (Abstract)
 
`26.` Yu F, Kincaide H, Carlson R. An Empirical Study Evaluating ChatGPT 's Performance in Generating Search Strategies for Systematic Reviews. *Proceedings of the Association for Information Science and Technology.* 2024;61:423-434. doi:10.1002/pra2.1039 · [Access through your institution]([redacted resolver])
 
> [26.1] Using the Peer Review of Electronic Search Strategies (PRESS) framework, we employed a two‐round testing format for each version. (Abstract)
 
> [26.2] Both qualitative and quantitative evaluation results confirmed ChatGPT‐4's superiority. (Abstract)
 
`27.` Gotlib J, Cieślak I, Jaworski M, Panczyk MZ. Evidence-based advanced prompt engineeringin nursing research: quality analysisof ChatGPT-generated Boolean search query. *Pielegniarstwo XXI wieku / Nursing in the 21st Century.* 2025;24:9-19. doi:10.12923/pielxxiw-2025-0002 · [Access through your institution]([redacted resolver])
 
> [27.1] Our analysis of the results and evaluation of the quality of the ChatGPT-generated BSQ to the prompt: Create a Boolean search query for PUBMED to identify all papers relevant to measuring the cultural competence of nursing students demonstrated that none of the currently available ChatGPT models, nor any of the advanced prompt engineering methods described in the existing research, 15 produced a fully correct ChatGPT-generated BSQ. (Discussion)
 
> [27.2] Significant variability in search outcomes was observed across different models and methods of prompting. (Abstract)
 
`28.` De Jesus AF, Santarem Segundo JE. Uso do ChatGPT em Revisões Sistemáticas da Literatura: preenchimento do protocolo de pesquisa. *Workshop de Informação, Dados e Tecnologia (WIDAT).* 2023. doi:10.22477/vi.widat.19
 
> [28.1] Resultados: Como resultados observou-se que foram gerados modelos diferentes de protocolos, inclusive quando uma segunda solicitação foi feita utilizando um mesmo prompt. (Abstract)
 
`29.` Tam WSW, Tung N, Lee SH, Štiglic G, Huynh T, Tang A. Development and Evaluation of a Generative AI Chatbot for Database Searching in Systematic Review. *Journal of Nursing Scholarship.* 2026;58:e70076-e70076. doi:10.1111/jnu.70076 · [Access through your institution]([redacted resolver])
 
> [29.1] For evaluation, we randomly sampled 50 Cochrane SRs published in 2024. (Abstract)
 
> [29.2] In the main sample (1169 studies; median 13.5 studies per SR), the chatbot identified a median of 67.4% of included studies (IQR: 43.1%-88.4%). (Abstract)
 
> [29.3] When limited to indexed studies (n = 1114), retrieval rose to 72.0% (IQR: 46.0%-92.5%). (Abstract)
 
> [29.4] Conclusions: A GAI-based chatbot can rapidly generate SR searches (~67%-72% identification), serving as a useful starting point but not a replacement for expert-led approaches. (Abstract)
 
`30.` Yao JJ, Lopez RD, Rizk AA, Aggarwal ML, Namdari S. Evaluation of a Popular Large Language Model in Orthopedic Literature Review: Comparison to Previously Published Reviews.. *The archives of bone and joint surgery.* 2025;13:460-469. doi:10.22038/abjs.2025.84896.3874
 
> [30.1] Results: ChatGPT captured a median of 91% (interquartile range, IQR 84%, 94%) of articles in the published systematic reviews. (Abstract)
 
> [30.2] On in-depth screening of manuscripts, ChatGPT captured only 55% of target publications; however, this improved to 100% on review of the manuscripts that ChatGPT identified on this step. (Abstract)
 
`31.` Ruksakulpiwat S, Phianhasin L, Benjasirisan C, et al. Assessing the Efficacy of ChatGPT Versus Human Researchers in Identifying Relevant Studies on mHealth Interventions for Improving Medication Adherence in Patients With Ischemic Stroke When Conducting Systematic Reviews: Comparative Analysis. *JMIR mhealth and uhealth.* 2024;12:e51526-e51526. doi:10.2196/51526 · [Access through your institution]([redacted resolver])
 
> [31.1] A total of 10 studies were included based on search terms generated by ChatGPT, of which 6 (60%) overlapped with studies identified by human researchers. (Abstract)
 
> [31.2] The precision in accurately identifying relevant studies was higher in human researchers (0.86) than in ChatGPT (0.77). (Abstract)
 
> [31.3] This is consistent with the percentage of relevance, where human researchers (9.8%) demonstrated a higher percentage of relevance than ChatGPT (3%). (Abstract)
 
`32.` Lieberum J, Toews M, Metzendorf M, et al. Large language models for conducting systematic reviews: on the rise, but not yet ready for use—a scoping review. *Journal of Clinical Epidemiology.* 2025;181:111746-111746. doi:10.1016/j.jclinepi.2025.111746 · [Access through your institution]([redacted resolver])
 
> [32.1] Of the 196 included reports, 159 described more traditional ML techniques, 37 focused on LLMs. (Results)
 
> [32.2] LLM approaches covered 10 of 13 defined SR steps, most frequently literature search (n=15, 41%), study selection (n=14, 38%), and data extraction (n=11, 30%). (Results)
 
> [32.3] In half of the studies, authors evaluated LLM use as promising (n = 20, 54%), one-quarter as neutral (n = 9, 24%) and one-fifth as nonpromising (n = 8, 22%). (Abstract)
 
> [32.4] Conclusion: Although LLMs show promise in supporting SR creation, fully established or validated applications are often lacking. (Abstract)
 
`33.` Rashid M, Yi CS, Sathapanasiri T, et al. Role of Generative Artificial Intelligence in Assisting Systematic Review Process in Health Research: A Systematic Review. *Value in Health.* 2025;28:1665-1682. doi:10.1016/j.jval.2025.07.001 · [Access through your institution]([redacted resolver])
 
> [33.1] Results: Out of 7418 records screened, 30 studies were included. (Abstract)
 
> [33.2] GAI appears to be effective for participant, intervention, comparator, and outcome formulation and data extraction processes, including complex information. (Abstract)
 
> [33.3] However, because of inconsistent reliability, GAI is not recommended for literature search and study selection as it may retrieve nonrelevant articles and yield inconsistent results. (Abstract)
 
`34.` Adam GP, Davies MC, Caputo EL, et al. Artificial intelligence tools for evidence synthesis in the biomedical field: A living rapid review and evidence map. *Research Synthesis Methods.* 2026. doi:10.1017/rsm.2026.10118 · [Access through your institution]([redacted resolver])
 
> [34.1] We included 134 studies. (Abstract)
 
> [34.2] Search automation tools showed poor recall (median 17%), although human-in-the-loop approaches improved performance. (Abstract)
 
> [34.3] AI tools can meaningfully reduce burden in study design identification and abstract screening but perform inconsistently across other evidence synthesis tasks. (Abstract)
 
`35.` Adam GP, Davies MC, George J, et al. Machine Learning Tools To (Semi-)Automate Evidence Synthesis: A Rapid Review and Evidence Map. 2025. doi:10.23970/ahrqepcwhitepapermachine2
 
> [35.1] We included 95 studies: 56 in the original report, 21 in the October 2024 interim update, and 18 in the April 2025 update. (Abstract)
 
> [35.2] In contrast, tools for searching had low recall (median 14%) and precision (median 0.09), and data extraction tools varied widely, with a median 66% of data correctly extracted. (Abstract)
 
`36.` Picalho AC, Nascimento MR, Fadel LM. Use of generative artificial intelligence in medical libraries: A scoping review. *Daluang Journal of Library and Information Science.* 2026;6:88-96. doi:10.21580/daluang.v6i1.2026.32053 · [Access through your institution]([redacted resolver])
 
> [36.1] Among primaries, five directly used GPT-family models (GPT-4/ChatGPT/GPT-4o or Perplexity layered on GPT-4) to answer clinical questions, support search-strategy design, trial library tasks, and integrate source-linked answers in a national portal. (Abstract)
 
> [36.2] LLM-generated search strategies exhibited variability and underperformed compared with human designs. (Abstract)
 
> [36.3] In its current state, GenAI works best as a copilot useful for drafting, triage, and initial sense-making, while librarians remain essential for high-precision tasks (performance), quality control (reliability), and governance. (Abstract)
 
`37.` Bencze B, Sokolowski A, Lee J, et al. Comparing Manual and ChatGPT Deep Research on Systematic Search and Selection in the PubMed Database on the Topic of Dental Implantology. *International Journal of Dentistry.* 2025;2025:2677641-2677641. doi:10.1155/ijod/2677641 · [Access through your institution]([redacted resolver])
 
> [37.1] ChatGPT had high specificity (98%) and low sensitivity (47.8%), with a statistically significant difference compared to manual search and selection. (Abstract)
 
`38.` Budau L, Finney R, Ensan F. Empowering open medium-sized generative language models for effective structured search in biomedical systematic reviews. *International Journal of Medical Informatics.* 2026;216:106463-106463. doi:10.1016/j.ijmedinf.2026.106463 · [Access through your institution]([redacted resolver])
 
> [38.1] Conclusion: This work demonstrates that fine-tuned, open-source, medium-sized generative models can match or exceed the performance of much larger commercial LLMs in Boolean query generation for biomedical SLRs. (Abstract)
 
`39.` Xie C, Huang X, Zhengquan D, Huang K, Wang B, Liang H. Evaluating Large Language Models for Query Refinement in Systematic Review Retrieval of Traditional Chinese Medicine. *Current Bioinformatics.* 2026;21. doi:10.2174/0115748936492177260915061800 · [Access through your institution]([redacted resolver])
 
> [39.1] Because different models were evaluated in different disease domains and no formal inferential comparisons were performed, these findings are descriptive rather than evidence of model superiority. (Abstract)
 
`40.` Lai H, Sousa‐Pinto B, Cao C, et al. Large language models for systematic reviews were reported to perform well but rarely with verifiable safeguards: a cross-sectional study. *Journal of Clinical Epidemiology.* 2026;197:112383-112383. doi:10.1016/j.jclinepi.2026.112383 · [Access through your institution]([redacted resolver])
 
> [40.1] Although 60.6% of assessments were rated as having a low risk, key safeguards against overfitting and data leakage were rarely reported; for example, locking the test set before prompt optimization, a basic protection against information leakage, was not reported in 99.8% of tasks. (Abstract)
