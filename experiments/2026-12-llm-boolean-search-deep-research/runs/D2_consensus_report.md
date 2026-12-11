<!-- Consensus report (interaction 'document' field), copied from raw/016_Consensus_get_thread.json with that file's redactions. -->

# How well do large language models (LLMs) work to generate Boolean search…

**Question:** How well do large language models (LLMs) work to generate Boolean search strategies for evidence synthesis? Identify studies that empirically evaluate LLMs generating or refining Boolean database search strategies for systematic reviews, scoping reviews, rapid reviews, meta-analyses or other evidence syntheses, for example by comparing LLM-generated strategies with those of expert searchers or information specialists or with published strategies, and measuring recall (sensitivity), precision, number of records retrieved, retrieval of known included studies, errors in syntax or controlled vocabulary, or quality ratings such as PRESS. Also identify systematic reviews, scoping reviews and meta-analyses of such evaluations. Only include papers that report empirical research on LLM-generated Boolean search strategies for evidence synthesis, or that are systematic reviews, scoping reviews or meta-analyses on this topic; exclude commentaries, editorials and narrative reviews. Include relevant studies regardless of whether results favour LLMs or human searchers. Provide a ranked list of relevant papers, most relevant first, with titles and DOIs where available, and summarise the evidence. Aim for at least 20 relevant papers if available, and list every relevant paper you find; do not pad with irrelevant papers.

# **LLMs can generate Boolean search strategies**, but current evidence shows **mixed recall** and consistent need for expert oversight.

Across direct evaluations, zero-shot or lightly prompted general LLMs usually produce usable but incomplete Boolean strategies: they often retrieve fewer relevant studies than expert or published searches, while sometimes improving precision or reducing workload [[1.1]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[2.1]](https://consensus.app/papers/cassai-dost-evaluating-the-utility-of-large-language-models-in/w:e5cd0670-6f47-40a3-84f1-01c1950d136c/) [[3.1]](https://consensus.app/papers/tam-tung-development-and-evaluation-of-a-generative-ai/w:124fb1fb-2ae8-4764-92cd-56883591638a/) [[4.1]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/). The clearest pattern is that search performance depends heavily on model choice, prompting, seed examples, and whether the system is fine-tuned or retrieval-optimized rather than used out of the box [[5.1]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[5.2]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[6.1]](https://consensus.app/papers/wang-scells-autobool-reinforcementlearned-llm-for-effective/w:871cff4a-7dd1-4e9b-a842-6b6832fb884c/) [[7.1]](https://consensus.app/papers/chen-liu-medragent-an-automatic-literature-retrieval-and/w:03b1676f-46a5-42f0-94ed-9971095aeb1f/).

## Large Language Models for Boolean Search Performance

| Evidence Strength | Claim |
|---|---|
| Evidence strength: Strong (8/10) | **General-purpose LLMs usually underperform expert or published searches on recall**, though they can be useful starting points or adjuncts rather than replacements [[1.1]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[8.1]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/) [[2.1]](https://consensus.app/papers/cassai-dost-evaluating-the-utility-of-large-language-models-in/w:e5cd0670-6f47-40a3-84f1-01c1950d136c/) [[3.1]](https://consensus.app/papers/tam-tung-development-and-evaluation-of-a-generative-ai/w:124fb1fb-2ae8-4764-92cd-56883591638a/) [[4.1]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) |
| Evidence strength: Moderate (7/10) | **Prompting, seed selection, and model choice materially change effectiveness**, and guided or structured workflows usually beat naive prompting [[5.1]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[5.2]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[5.1]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[9.1]](https://consensus.app/papers/nasser-trad-chained-prompting-for-better-systematic-review/w:2a607f54-74f4-4d0a-813a-87b0d63d8b61/) [[10.1]](https://consensus.app/papers/gotlib-cieślak-evidencebased-advanced-prompt-engineeringin/w:b662c4fe-3da5-4752-9f34-56012c192ab5/) |
| Evidence strength: Moderate (6/10) | **Fine-tuned, RL-trained, or RAG-grounded systems can substantially improve retrieval**, sometimes approaching expert-authored queries, but evidence is newer and less independently replicated [[6.1]](https://consensus.app/papers/wang-scells-autobool-reinforcementlearned-llm-for-effective/w:871cff4a-7dd1-4e9b-a842-6b6832fb884c/) [[6.2]](https://consensus.app/papers/wang-scells-autobool-reinforcementlearned-llm-for-effective/w:871cff4a-7dd1-4e9b-a842-6b6832fb884c/) [[11.1]](https://consensus.app/papers/budau-finney-empowering-open-mediumsized-generative-language/w:419a6a79-b83d-493a-bd44-ffd07009a981/) [[11.2]](https://consensus.app/papers/budau-finney-empowering-open-mediumsized-generative-language/w:419a6a79-b83d-493a-bd44-ffd07009a981/) [[7.1]](https://consensus.app/papers/chen-liu-medragent-an-automatic-literature-retrieval-and/w:03b1676f-46a5-42f0-94ed-9971095aeb1f/) |

**Figure 1:** Evidence strength for major conclusions on Boolean search generation

LLM Boolean-search research has moved from early prompting studies to trained retrieval systems and broader evidence syntheses.

- **Jul 2023**
  - 1 paper: [[1]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/)
- **May 2024**
  - 1 paper: [[12]](https://consensus.app/papers/ruksakulpiwat-phianhasin-assessing-the-efficacy-of-chatgpt-versus-human/w:973b85e9-7008-46ea-a6d5-7a86c9772b38/)
- **Jul 2024**
  - 1 paper: [[8]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/)
- **Oct 2024**
  - 1 paper: [[13]](https://consensus.app/papers/yu-kincaide-an-empirical-study-evaluating-chatgpt-s/w:c978ae0f-ab19-4d78-84aa-45a8b9bd5769/)
- **Dec 2024**
  - 1 paper: [[14]](https://consensus.app/papers/staudinger-kusa-a-reproducibility-and-generalizability-study-of/w:ed137fa1-310b-43a5-9c54-b82d39599189/)
- **Jan 2025**
  - 2 papers: [[2]](https://consensus.app/papers/cassai-dost-evaluating-the-utility-of-large-language-models-in/w:e5cd0670-6f47-40a3-84f1-01c1950d136c/) [[15]](https://consensus.app/papers/yao-lopez-evaluation-of-a-popular-large-language-model-in/w:81edd902-3144-412f-8613-2eaa50f58154/)
- **Feb 2025**
  - 2 papers: [[16]](https://consensus.app/papers/lieberum-toews-large-language-models-for-conducting-systematic/w:e837022d-1060-4b77-9fca-995f508c1546/) [[17]](https://consensus.app/papers/picalho-oliveira-inteligência-artificial-no-levantamento/w:6ed5d079-1f8f-4f99-a8a4-c319bff473e0/)
- **Mar 2025**
  - 1 paper: [[10]](https://consensus.app/papers/gotlib-cieślak-evidencebased-advanced-prompt-engineeringin/w:b662c4fe-3da5-4752-9f34-56012c192ab5/)
- **May 2025**
  - 1 paper: [[18]](https://consensus.app/papers/gitman-maxwell-enhancing-search-strategies-for-systematic-reviews/w:1c4ea8ff-63d8-45c1-b5f9-93a6d4f1087a/)
- **Jul 2025**
  - 1 paper: [[5]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/)
- **Sep 2025**
  - 1 paper: [[7]](https://consensus.app/papers/chen-liu-medragent-an-automatic-literature-retrieval-and/w:03b1676f-46a5-42f0-94ed-9971095aeb1f/)
- **Nov 2025**
  - 1 paper: [[9]](https://consensus.app/papers/nasser-trad-chained-prompting-for-better-systematic-review/w:2a607f54-74f4-4d0a-813a-87b0d63d8b61/)
- **Dec 2025**
  - 2 papers: [[4]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) [[19]](https://consensus.app/papers/walz-human-vs-machine-in-medical-search-strategy/w:9fdaa152-b478-4d7e-98c1-479ab322f674/)
- **Jan 2026**
  - 1 paper: [[6]](https://consensus.app/papers/wang-scells-autobool-reinforcementlearned-llm-for-effective/w:871cff4a-7dd1-4e9b-a842-6b6832fb884c/)
- **Mar 2026**
  - 1 paper: [[3]](https://consensus.app/papers/tam-tung-development-and-evaluation-of-a-generative-ai/w:124fb1fb-2ae8-4764-92cd-56883591638a/)
- **May 2026**
  - 1 paper: [[11]](https://consensus.app/papers/budau-finney-empowering-open-mediumsized-generative-language/w:419a6a79-b83d-493a-bd44-ffd07009a981/)
- **Jul 2026**
  - 1 paper: [[20]](https://consensus.app/papers/adamidi-chatzopoulos-scientific-knowledge-discovery-in-the-age-of-large/w:a7c06f9b-3bec-47a9-9e04-4010bc90ad8b/)
**Figure 2:** Timeline of LLM Boolean search strategy evaluation studies

The timeline shows a fast shift from proof-of-concept ChatGPT comparisons in 2023-2024 to stronger benchmark, fine-tuning, and reinforcement-learning systems in 2025-2026. It also shows that direct comparative evidence remains concentrated in biomedicine and PubMed-focused workflows, with fewer robust multi-database or prospective evaluations [[16.1]](https://consensus.app/papers/lieberum-toews-large-language-models-for-conducting-systematic/w:e837022d-1060-4b77-9fca-995f508c1546/) [[20.1]](https://consensus.app/papers/adamidi-chatzopoulos-scientific-knowledge-discovery-in-the-age-of-large/w:a7c06f9b-3bec-47a9-9e04-4010bc90ad8b/).

## Early Prompting Evidence

The first benchmark study found that ChatGPT could generate Boolean queries with high precision but at a cost to recall, making it more plausible for rapid reviews or scoping than for exhaustive systematic reviews [[1.1]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.2]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[1.3]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/). A later reproducibility study showed that results vary across models and runs, and highlighted failures such as missing synonyms, weak term organization, and omission of trial filters [[14.1]](https://consensus.app/papers/staudinger-kusa-a-reproducibility-and-generalizability-study-of/w:ed137fa1-310b-43a5-9c54-b82d39599189/) [[14.2]](https://consensus.app/papers/staudinger-kusa-a-reproducibility-and-generalizability-study-of/w:ed137fa1-310b-43a5-9c54-b82d39599189/) [[14.3]](https://consensus.app/papers/staudinger-kusa-a-reproducibility-and-generalizability-study-of/w:ed137fa1-310b-43a5-9c54-b82d39599189/).

Reassessment work then showed that some disagreements between early studies were methodological rather than substantive: prompt design, validation of generated queries, and seed-study selection all changed performance materially [[5.3]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[5.1]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[5.4]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/). In that reassessment, refinement tended to improve precision but often lowered recall, and some smaller or newer models frequently failed to emit valid Boolean strings [[5.5]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[5.6]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/).

### Key Figures
These benchmark papers matter because they show the core trade-off the field keeps rediscovering: LLMs can compress result sets and sometimes improve precision, but exhaustive recall remains fragile. They also show that variance across prompts and seeds is not a minor technicality; it is central to whether a generated search is usable [[1.1]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[5.1]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[5.7]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/).
Topic-by-topic variability boxplot for effectiveness of using different seed studies for guided prompt query formulation. [[1]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/)

*How to read: Each boxplot summarizes effectiveness for a review topic under different seed-study choices. Compare spread across topics to judge how much seed selection changes outcomes.*
**Figure 3:** Seed-study choice changes query effectiveness across review topics

Recall variability of formulated Boolean queries using prompts p3 and p4 for the Seed collection. [[5]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/)

*How to read: The figure compares recall distributions across prompt variants for the benchmark collection. Wider spread means more variable performance across topics.*
**Figure 4:** Recall variability across prompt designs for Boolean generation

## Head-to-Head Studies Against Humans or Published Strategies

In a fine-tuned open-source system evaluated on 57 systematic reviews, the median sensitivity of generated PubMed queries was 85%, but librarians judged the tool not ready for unsupervised workflow use and more suitable for scoping or draft-query support [[8.2]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/) [[8.1]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/) [[8.3]](https://consensus.app/papers/adam-deyoung-literature-search-sandbox-a-large-language-model/w:14f7fd04-5602-49f8-911b-9545c7231598/). In a custom chatbot evaluation using 50 Cochrane reviews, median identification of included studies was 67.4%, rising to 72.0% when limited to indexed studies, which again supports use as a starting point rather than replacement [[3.2]](https://consensus.app/papers/tam-tung-development-and-evaluation-of-a-generative-ai/w:124fb1fb-2ae8-4764-92cd-56883591638a/) [[3.1]](https://consensus.app/papers/tam-tung-development-and-evaluation-of-a-generative-ai/w:124fb1fb-2ae8-4764-92cd-56883591638a/) [[3.3]](https://consensus.app/papers/tam-tung-development-and-evaluation-of-a-generative-ai/w:124fb1fb-2ae8-4764-92cd-56883591638a/) [[3.4]](https://consensus.app/papers/tam-tung-development-and-evaluation-of-a-generative-ai/w:124fb1fb-2ae8-4764-92cd-56883591638a/).

Specialty-topic head-to-head studies usually favor human or published strategies on sensitivity. In anesthesiology, original review search strings had a 65% median retrieval rate versus 24% for a structured “Meta-Analysis Librarian” model and 6% for ChatGPT-4o [[2.1]](https://consensus.app/papers/cassai-dost-evaluating-the-utility-of-large-language-models-in/w:e5cd0670-6f47-40a3-84f1-01c1950d136c/) [[2.2]](https://consensus.app/papers/cassai-dost-evaluating-the-utility-of-large-language-models-in/w:e5cd0670-6f47-40a3-84f1-01c1950d136c/) [[2.3]](https://consensus.app/papers/cassai-dost-evaluating-the-utility-of-large-language-models-in/w:e5cd0670-6f47-40a3-84f1-01c1950d136c/). In a Korean librarian comparison across PubMed, Embase, and Cochrane, the human expert had the highest sensitivity at 54.7%, with Gemini 2.5 at 49.6% and ChatGPT-5 at 46.8%, while precision remained below 1% for all groups [[4.2]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) [[4.3]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) [[4.1]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) [[4.4]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/).

PRESS-style and syntax-focused evaluations show a different pattern: newer models often look better on formal structure than on retrieval completeness. ChatGPT-4 outperformed ChatGPT-3.5 on PRESS-based assessment and especially on MeSH suggestion and strategy refinement [[13.1]](https://consensus.app/papers/yu-kincaide-an-empirical-study-evaluating-chatgpt-s/w:c978ae0f-ab19-4d78-84aa-45a8b9bd5769/) [[13.2]](https://consensus.app/papers/yu-kincaide-an-empirical-study-evaluating-chatgpt-s/w:c978ae0f-ab19-4d78-84aa-45a8b9bd5769/) [[13.3]](https://consensus.app/papers/yu-kincaide-an-empirical-study-evaluating-chatgpt-s/w:c978ae0f-ab19-4d78-84aa-45a8b9bd5769/). ChatGPT-4.1 could translate research questions into Ovid-style syntax reasonably well, but still showed major weaknesses in subject heading and text-word selection [[19.1]](https://consensus.app/papers/walz-human-vs-machine-in-medical-search-strategy/w:9fdaa152-b478-4d7e-98c1-479ab322f674/) [[19.2]](https://consensus.app/papers/walz-human-vs-machine-in-medical-search-strategy/w:9fdaa152-b478-4d7e-98c1-479ab322f674/) [[19.3]](https://consensus.app/papers/walz-human-vs-machine-in-medical-search-strategy/w:9fdaa152-b478-4d7e-98c1-479ab322f674/).

Search-string quality studies repeatedly report controlled-vocabulary and syntax problems. Generative AI improved structural systematicity with better prompts, but still struggled with truncation, field tags, and correct MeSH or Emtree use [[4.5]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) [[4.6]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/). Other empirical work also found Boolean-operator and advanced-operator errors, even when overall command-following was stronger for ChatGPT than for Gemini or Copilot [[17.1]](https://consensus.app/papers/picalho-oliveira-inteligência-artificial-no-levantamento/w:6ed5d079-1f8f-4f99-a8a4-c319bff473e0/) [[17.2]](https://consensus.app/papers/picalho-oliveira-inteligência-artificial-no-levantamento/w:6ed5d079-1f8f-4f99-a8a4-c319bff473e0/).

LLMs sometimes do find additional relevant studies that humans missed, so the literature does not support a simple “humans always win” summary. In one mHealth review, ChatGPT-generated terms led to 10 included studies versus 6 for human-generated terms, though humans had better precision and a higher relevance rate [[12.1]](https://consensus.app/papers/ruksakulpiwat-phianhasin-assessing-the-efficacy-of-chatgpt-versus-human/w:973b85e9-7008-46ea-a6d5-7a86c9772b38/) [[12.2]](https://consensus.app/papers/ruksakulpiwat-phianhasin-assessing-the-efficacy-of-chatgpt-versus-human/w:973b85e9-7008-46ea-a6d5-7a86c9772b38/) [[12.3]](https://consensus.app/papers/ruksakulpiwat-phianhasin-assessing-the-efficacy-of-chatgpt-versus-human/w:973b85e9-7008-46ea-a6d5-7a86c9772b38/). In orthopedics, ChatGPT captured a median of 91% of articles in published reviews before screening and 75% after abstract screening, although performance dropped on deeper manuscript-level selection [[15.1]](https://consensus.app/papers/yao-lopez-evaluation-of-a-popular-large-language-model-in/w:81edd902-3144-412f-8613-2eaa50f58154/) [[15.2]](https://consensus.app/papers/yao-lopez-evaluation-of-a-popular-large-language-model-in/w:81edd902-3144-412f-8613-2eaa50f58154/) [[15.3]](https://consensus.app/papers/yao-lopez-evaluation-of-a-popular-large-language-model-in/w:81edd902-3144-412f-8613-2eaa50f58154/).

Query-refinement rather than full generation can be more promising for specific sub-tasks. GPT-4 detected all deliberately introduced omission errors in drug-harms search strategies and recreated 49% of omitted keywords by strict matching and 71% by semantic matching [[18.1]](https://consensus.app/papers/gitman-maxwell-enhancing-search-strategies-for-systematic-reviews/w:1c4ea8ff-63d8-45c1-b5f9-93a6d4f1087a/) [[18.2]](https://consensus.app/papers/gitman-maxwell-enhancing-search-strategies-for-systematic-reviews/w:1c4ea8ff-63d8-45c1-b5f9-93a6d4f1087a/) [[18.3]](https://consensus.app/papers/gitman-maxwell-enhancing-search-strategies-for-systematic-reviews/w:1c4ea8ff-63d8-45c1-b5f9-93a6d4f1087a/). A Traditional Chinese Medicine refinement study similarly found that LLM-assisted retrieval often improved observed precision and F1 but generally had slightly lower recall than manual queries, with results highly sensitive to prompt and disease domain [[21.1]](https://consensus.app/papers/xie-huang-evaluating-large-language-models-for-query/w:6b3c6878-cf92-41cd-b2ae-94d26045eaad/) [[21.2]](https://consensus.app/papers/xie-huang-evaluating-large-language-models-for-query/w:6b3c6878-cf92-41cd-b2ae-94d26045eaad/) [[21.3]](https://consensus.app/papers/xie-huang-evaluating-large-language-models-for-query/w:6b3c6878-cf92-41cd-b2ae-94d26045eaad/) [[21.4]](https://consensus.app/papers/xie-huang-evaluating-large-language-models-for-query/w:6b3c6878-cf92-41cd-b2ae-94d26045eaad/).

Direct human-versus-AI evidence also extends beyond biomedicine. In a fisheries scoping-review case, ChatGPT helped brainstorm terms and search-string structure, but could not generate a useful search string without substantial prompting [[22.1]](https://consensus.app/papers/spillias-tuohy-humanai-collaboration-to-identify-literature-for/w:4ee6296a-82af-48ee-9ffb-9957146e0dfa/) [[22.2]](https://consensus.app/papers/spillias-tuohy-humanai-collaboration-to-identify-literature-for/w:4ee6296a-82af-48ee-9ffb-9957146e0dfa/) [[22.3]](https://consensus.app/papers/spillias-tuohy-humanai-collaboration-to-identify-literature-for/w:4ee6296a-82af-48ee-9ffb-9957146e0dfa/). In pediatric dentistry, expert searchers identified 1,261 records versus 569 for ChatGPT and 285 for Gemini, again showing lower retrieval yield despite usefulness elsewhere in the workflow [[23.1]](https://consensus.app/papers/rokhshad-mohammad-chatbots-for-conducting-systematic-reviews-in/w:2a6acc59-8548-4057-bebd-c09c3a67b09b/) [[23.2]](https://consensus.app/papers/rokhshad-mohammad-chatbots-for-conducting-systematic-reviews-in/w:2a6acc59-8548-4057-bebd-c09c3a67b09b/).

Search quality across five scenarios varies sharply by model and prompting.

| Study | Comparator | Main Search Finding | DOI |
|---|---|---|---|
| Wang et al. 2023 | SOTA methods, benchmarks | High precision, lower recall | 10.1145/3539618.3591703 |
| Adam et al. 2024 | Evaluation SR queries, librarians | Median sensitivity 85%; not workflow-ready | 10.1093/jamiaopen/ooae098 |
| Tam et al. 2026 | 50 Cochrane reviews | Median included-study retrieval 67.4% | 10.1111/jnu.70076 |
| DE CASSAI et al. 2025 | Published anesthesiology searches | Original strings outperform LLMs on retrieval | 10.1136/rapm-2024-106231 |
| Park et al. 2025 | Medical librarian | Human sensitivity highest; all low precision | 10.69528/jkmla.2025.52.1.28 |

**Figure 5:** Representative direct evaluations of LLM-generated search strategies

## Trained, Retrieval-Optimized, and Agentic Systems

The strongest positive results come from systems that move beyond naive prompting. FASS-BSLR reported a ChatGPT-based method that outperformed several baselines and manual queries on early-rank metrics, though not on Recall@1000, which remained a key advantage for manual searches [[24.1]](https://consensus.app/papers/budau-ensan-fully-automated-scholarly-search-for-biomedical/w:dd4cac0a-e722-4ad0-b81d-3611ef78628b/) [[24.2]](https://consensus.app/papers/budau-ensan-fully-automated-scholarly-search-for-biomedical/w:dd4cac0a-e722-4ad0-b81d-3611ef78628b/) [[24.3]](https://consensus.app/papers/budau-ensan-fully-automated-scholarly-search-for-biomedical/w:dd4cac0a-e722-4ad0-b81d-3611ef78628b/). This matters because high recall at deeper ranks is exactly the criterion systematic reviews care about most [[24.4]](https://consensus.app/papers/budau-ensan-fully-automated-scholarly-search-for-biomedical/w:dd4cac0a-e722-4ad0-b81d-3611ef78628b/).

Fine-tuned open-source biomedical models also now outperform prompt-only commercial models on some benchmarks. BioGPT and BioT5 systems surpassed traditional TAR models and several commercial LLMs on CLEF TAR and FASS-BSLR, with BioGPT more than doubling some baseline recall values on FASS [[11.3]](https://consensus.app/papers/budau-finney-empowering-open-mediumsized-generative-language/w:419a6a79-b83d-493a-bd44-ffd07009a981/) [[11.1]](https://consensus.app/papers/budau-finney-empowering-open-mediumsized-generative-language/w:419a6a79-b83d-493a-bd44-ffd07009a981/) [[11.2]](https://consensus.app/papers/budau-finney-empowering-open-mediumsized-generative-language/w:419a6a79-b83d-493a-bd44-ffd07009a981/). Reinforcement-learned AutoBool goes further, outperforming zero-shot and few-shot prompting and approaching expert-authored queries while retrieving 10-16 times fewer documents [[25.1]](https://consensus.app/papers/autobool-an-reinforcementlearning-trained-llm-for/w:2551a88b-265c-4319-9eb4-ce19a9e6604a/) [[25.2]](https://consensus.app/papers/autobool-an-reinforcementlearning-trained-llm-for/w:2551a88b-265c-4319-9eb4-ce19a9e6604a/) [[25.3]](https://consensus.app/papers/autobool-an-reinforcementlearning-trained-llm-for/w:2551a88b-265c-4319-9eb4-ce19a9e6604a/).

RAG-grounded systems can also raise recall by constraining vocabulary and query construction. MedRAGent, which used the official MeSH database, reported overall recall of 0.8308 with precision of 0.0271 in Boolean query construction across six topics [[7.2]](https://consensus.app/papers/chen-liu-medragent-an-automatic-literature-retrieval-and/w:03b1676f-46a5-42f0-94ed-9971095aeb1f/) [[7.1]](https://consensus.app/papers/chen-liu-medragent-an-automatic-literature-retrieval-and/w:03b1676f-46a5-42f0-94ed-9971095aeb1f/). Chained prompting pipelines also reported high average recall, around 0.9 on a LEADSInstruct subset, suggesting that decomposed, multi-step prompting can outperform single-shot generation [[9.2]](https://consensus.app/papers/nasser-trad-chained-prompting-for-better-systematic-review/w:2a607f54-74f4-4d0a-813a-87b0d63d8b61/) [[9.1]](https://consensus.app/papers/nasser-trad-chained-prompting-for-better-systematic-review/w:2a607f54-74f4-4d0a-813a-87b0d63d8b61/) [[9.3]](https://consensus.app/papers/nasser-trad-chained-prompting-for-better-systematic-review/w:2a607f54-74f4-4d0a-813a-87b0d63d8b61/).

Some broader evidence-synthesis agents report very strong search recall, but they are not clean one-to-one tests of standalone Boolean-string generation. TrialMind reported search recall of 0.711-0.834 compared with a human baseline of 0.138-0.232 within its benchmark, and LEADS improved user recall and time in downstream selection tasks [[26.1]](https://consensus.app/papers/wang-cao-accelerating-clinical-evidence-synthesis-with/w:7ff94013-5606-4e8e-900a-0078c8c79135/) [[27.1]](https://consensus.app/papers/wang-cao-a-foundation-model-for-humanai-collaboration-in/w:86373679-a5ff-4d8c-a8f4-70c591ac5fb5/) [[27.2]](https://consensus.app/papers/wang-cao-a-foundation-model-for-humanai-collaboration-in/w:86373679-a5ff-4d8c-a8f4-70c591ac5fb5/). These systems are best read as evidence that domain training and multi-stage retrieval pipelines help, not that generic chatbots alone can replace expert search construction.

The performance of (a) basic methods, and (b) generative methods in terms of Precision, Recall, NDCG, and MAP in the positions of 10, 100, and 1000, and F1 score (F- Measure) over FASS-BSLR, Set-A. Bold numbers indicate the highest number in each column. [[24]](https://consensus.app/papers/budau-ensan-fully-automated-scholarly-search-for-biomedical/w:dd4cac0a-e722-4ad0-b81d-3611ef78628b/)

*How to read: Rows compare retrieval methods and columns report precision, recall, ranking, and F-measures at several cutoffs. Compare manual queries with generative methods across deeper cutoffs.*
**Figure 6:** Benchmark retrieval metrics for manual and generative search methods

## Systematic Reviews and Broader Synthesis of the Evidence

Systematic and scoping reviews agree that search-strategy generation is one of the most studied LLM tasks in evidence synthesis, but not one of the most mature. A scoping review of LLMs for systematic reviews found literature search was the most frequent use case, yet overall conclusions across tasks were only about half promising and none represented fully validated implementation [[16.1]](https://consensus.app/papers/lieberum-toews-large-language-models-for-conducting-systematic/w:e837022d-1060-4b77-9fca-995f508c1546/) [[16.2]](https://consensus.app/papers/lieberum-toews-large-language-models-for-conducting-systematic/w:e837022d-1060-4b77-9fca-995f508c1546/) [[16.3]](https://consensus.app/papers/lieberum-toews-large-language-models-for-conducting-systematic/w:e837022d-1060-4b77-9fca-995f508c1546/). A broader systematic review of generative AI in evidence synthesis concluded that, for searching specifically, GenAI missed 68% to 96% of studies, with a median miss rate of 91% [[28.1]](https://consensus.app/papers/clark-barton-generative-artificial-intelligence-use-in-evidence/w:182a3495-3275-4bc4-8fee-284218d3756b/) [[28.2]](https://consensus.app/papers/clark-barton-generative-artificial-intelligence-use-in-evidence/w:182a3495-3275-4bc4-8fee-284218d3756b/) [[28.3]](https://consensus.app/papers/clark-barton-generative-artificial-intelligence-use-in-evidence/w:182a3495-3275-4bc4-8fee-284218d3756b/).

Another systematic review focused on health research reached a similar conclusion: generative AI appears useful for PICO formulation and data extraction, but is not recommended for literature searching because retrieval is inconsistent and often nonrelevant [[29.1]](https://consensus.app/papers/rashid-yi-role-of-generative-artificial-intelligence-in/w:ed837e5b-7d8d-42a6-85ec-3bfb4ca390e4/) [[29.2]](https://consensus.app/papers/rashid-yi-role-of-generative-artificial-intelligence-in/w:ed837e5b-7d8d-42a6-85ec-3bfb4ca390e4/) [[29.3]](https://consensus.app/papers/rashid-yi-role-of-generative-artificial-intelligence-in/w:ed837e5b-7d8d-42a6-85ec-3bfb4ca390e4/). A later rapid review likewise judged search-strategy development best suited to supportive rather than autonomous use [[30.1]](https://consensus.app/papers/fleurence-qureshı-the-use-of-generative-artificial-intelligence-in/w:d630e445-f0f5-4678-b435-cd3dd5b0ec1f/) [[30.2]](https://consensus.app/papers/fleurence-qureshı-the-use-of-generative-artificial-intelligence-in/w:d630e445-f0f5-4678-b435-cd3dd5b0ec1f/) [[30.3]](https://consensus.app/papers/fleurence-qureshı-the-use-of-generative-artificial-intelligence-in/w:d630e445-f0f5-4678-b435-cd3dd5b0ec1f/).

The living rapid review and evidence map is more nuanced because it combines LLM and non-LLM automation. It reports poor median recall for search automation overall at 17%, while noting that human-in-the-loop approaches improve performance [[31.1]](https://consensus.app/papers/adam-davies-artificial-intelligence-tools-for-evidence/w:19ee07bd-1d91-4095-8d18-d64a51b2e6d6/) [[31.2]](https://consensus.app/papers/adam-davies-artificial-intelligence-tools-for-evidence/w:19ee07bd-1d91-4095-8d18-d64a51b2e6d6/) [[31.3]](https://consensus.app/papers/adam-davies-artificial-intelligence-tools-for-evidence/w:19ee07bd-1d91-4095-8d18-d64a51b2e6d6/). That broader estimate should not be read as a Boolean-LLM-only pooled effect, but it reinforces the same practical message: unsupervised search automation remains unreliable.

Review-level summaries also stress reporting and reproducibility problems. A cross-sectional study of 229 LLM systematic-review evaluations found only moderate reporting transparency and almost no reporting of test-set-locking safeguards against leakage [[32.1]](https://consensus.app/papers/lai-sousa‐pinto-large-language-models-for-systematic-reviews-were/w:a04ee2c9-3937-45d0-82fc-d25955bc2f35/) [[32.2]](https://consensus.app/papers/lai-sousa‐pinto-large-language-models-for-systematic-reviews-were/w:a04ee2c9-3937-45d0-82fc-d25955bc2f35/) [[32.3]](https://consensus.app/papers/lai-sousa‐pinto-large-language-models-for-systematic-reviews-were/w:a04ee2c9-3937-45d0-82fc-d25955bc2f35/). This matters for Boolean search studies because prompt tuning and iterative testing can easily overfit small benchmark collections, making headline gains hard to trust unless evaluation protocols are explicit [[5.8]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/) [[5.9]](https://consensus.app/papers/wang-scells-reassessing-large-language-model-boolean-query/w:34bd976d-f3ae-473f-92e1-a63cb4f15231/).

## Ranked List of Relevant Papers

Most relevant first means prioritizing direct empirical evaluations of LLM-generated or LLM-refined Boolean database strategies for evidence synthesis, then systematic reviews or scoping reviews synthesizing such evidence, then more borderline but still eligible empirical studies.

| Rank | Paper | Why It Is Relevant | DOI |
|---|---|---|---|
| 1 | Can ChatGPT Write a Good Boolean Query for Systematic Review Literature Search? | Foundational direct benchmark of LLM Boolean generation and refinement for SR search | 10.1145/3539618.3591703 |
| 2 | Literature search sandbox: a large language model that generates search queries for systematic reviews | Large empirical evaluation plus librarian interviews | 10.1093/jamiaopen/ooae098 |
| 3 | Reassessing Large Language Model Boolean Query Generation for Systematic Reviews | Direct reproduction and extension of prior Boolean-generation studies | 10.1145/3726302.3730329 |
| 4 | A Reproducibility and Generalizability Study of Large Language Models for Query Generation | Multi-model replication study of Boolean query generation | 10.1145/3673791.3698432 |
| 5 | Development and Evaluation of a Generative AI Chatbot for Database Searching in Systematic Review | 50 Cochrane SRs; included-study retrieval rates | 10.1111/jnu.70076 |
| 6 | Quality Evaluation of Generative AI–Based Search Strategies in Systematic Reviews and Comparison of Search Performance with Human Expert (Medical Librarian) | Human expert versus ChatGPT/Gemini across 3 databases, PRESS plus recall/precision | 10.69528/jkmla.2025.52.1.28 |
| 7 | Evaluating the utility of large language models in generating search strings for systematic reviews in anesthesiology | 85 SRs; retrieval-rate comparison with published searches | 10.1136/rapm-2024-106231 |
| 8 | Human vs. machine in medical search strategy development: a comparative evaluation of ChatGPT-4.1 | PRESS-based comparison against expert strategies | 10.32384/jeahil21697 |
| 9 | An Empirical Study Evaluating ChatGPT's Performance in Generating Search Strategies for Systematic Reviews | PRESS evaluation of ChatGPT-3.5 vs 4 | 10.1002/pra2.1039 |
| 10 | Assessing the Quality of Biomedical Boolean Search Strings Generated by Prompted and Unprompted Models Using ChatGPT: A Pilot Study | Direct Boolean-search comparison with published outputs | 10.1080/02763869.2024.2440848 |
| 11 | Ability of ChatGPT to Generate Systematic Review Search Strategies Compared to a Published Search Strategy | Direct Medline comparison with a published review strategy | 10.1080/02763869.2025.2537075 |
| 12 | Enhancing search strategies for systematic reviews on drug Harms: An evaluation of the utility of ChatGPT in error detection and keyword generation | Direct refinement/error-detection evaluation | 10.1016/j.compbiomed.2025.110464 |
| 13 | Fully Automated Scholarly Search for Biomedical Systematic Literature Reviews | Benchmark including generative Boolean strategies versus manual queries | 10.1109/access.2024.3405529 |
| 14 | Empowering open medium-sized generative language models for effective structured search in biomedical systematic reviews | Fine-tuned open-source LLM benchmark for Boolean generation | 10.1016/j.ijmedinf.2026.106463 |
| 15 | AutoBool: Reinforcement-Learned LLM for Effective Automatic Systematic Reviews Boolean Query Generation | RL-trained Boolean generator approaching expert performance | 10.18653/v1/2026.eacl-long.68 |
| 16 | AutoBool: An Reinforcement-Learning trained LLM for Effective Automated Boolean Query Generation for Systematic Reviews | Preprint version of the same core study | 10.48550/arxiv.2602.00005 |
| 17 | MedRAGent: An Automatic Literature Retrieval and Screening System Utilizing Large Language Models with Retrieval-Augmented Generation | RAG-grounded Boolean-query construction with reported recall/precision | 10.1101/2025.09.18.25335860 |
| 18 | Chained Prompting for Better Systematic Review Search Strategies | Multi-step prompting evaluation with high reported recall | 10.1109/fllm67465.2025.11391048 |
| 19 | Evidence-based advanced prompt engineering in nursing research: quality analysis of ChatGPT-generated Boolean search query | Prompt/model comparison for Boolean query quality | 10.12923/pielxxiw-2025-0002 |
| 20 | Exploring the use of generative artificial intelligence in systematic searching: A comparative case study of a human librarian, ChatGPT-4 and ChatGPT-4 Turbo | Human librarian comparison for search-term and query generation | 10.1177/03400352241263532 |
| 21 | Human-AI collaboration to identify literature for evidence synthesis | Direct evaluation of search-string assistance in a scoping-review case | 10.1016/j.crsus.2024.100132 |
| 22 | Assessing the Efficacy of ChatGPT Versus Human Researchers in Identifying Relevant Studies on mHealth Interventions... | Human versus ChatGPT search-term generation in SR retrieval | 10.2196/51526 |
| 23 | Evaluation of a Popular Large Language Model in Orthopedic Literature Review: Comparison to Previously Published Reviews | Published-review benchmark including search strategy generation | 10.22038/abjs.2025.84896.3874 |
| 24 | Enhancing systematic reviews in orthodontics: a comparative examination of GPT-3.5 and GPT-4 for generating PICO-based queries... | Search-query generation evaluation in SR/meta-analysis sample | 10.1093/ejo/cjae011 |
| 25 | Evaluating Large Language Models for Query Refinement in Systematic Review Retrieval of Traditional Chinese Medicine | Direct LLM query-refinement study versus manual queries | 10.2174/0115748936492177260915061800 |
| 26 | Comparing LLMs and Proposing an ML-Based Approach for Search String Generation in Systematic Literature Reviews | Empirical comparison of LLM-generated search strings in SLRs | 10.5753/sbes.2025.11612 |
| 27 | A Collection of Systematic Reviews in Computer Science | Benchmark resource with baseline zero-shot LLM Boolean generation comparisons | 10.48550/arxiv.2604.16330 |
| 28 | A Collection of Systematic Reviews in Computer Science | Same work, proceedings version without DOI stated in supplied text | DOI not stated in the available text |
| 29 | Large language models for conducting systematic reviews: on the rise, but not yet ready for use—a scoping review | Systematic scoping review including literature-search applications | 10.1016/j.jclinepi.2025.111746 |
| 30 | Generative artificial intelligence use in evidence synthesis: A systematic review | Systematic review with explicit search-task findings | 10.1017/rsm.2025.16 |
| 31 | Role of Generative Artificial Intelligence in Assisting Systematic Review Process in Health Research: A Systematic Review | Systematic review concluding search use is inconsistent | 10.1016/j.jval.2025.07.001 |
| 32 | The Use of Generative Artificial Intelligence in Systematic Literature Reviews: A Rapid Review of the Literature | Rapid review across SR tasks including search strategy development | 10.1016/j.jval.2026.06.012 |
| 33 | The role of ChatGPT in developing systematic literature searches: an evidence summary | Systematically searched evidence summary focused on search development | 10.32384/jeahil20623 |
| 34 | Artificial intelligence tools for evidence synthesis in the biomedical field: A living rapid review and evidence map | Living rapid review with search-automation performance summary | 10.1017/rsm.2026.10118 |
| 35 | Towards the use of LLMs to generate search strings in Systematic Literature Review in Software Engineering... | Quasi-systematic mapping focused on this exact niche | 10.5753/sbes.2026.27478 |

The evidence base is now large enough to answer the question directly: LLMs can generate Boolean search strategies for evidence synthesis, but generic prompting usually sacrifices recall, introduces syntax or controlled-vocabulary errors, and still requires expert checking [[1.1]](https://consensus.app/papers/wang-scells-can-chatgpt-write-a-good-boolean-query-for/w:2f76b3b1-2f6b-4663-a46b-6a26bb3cb48f/) [[4.5]](https://consensus.app/papers/park-shin-quality-evaluation-of-generative-ai–based-search/w:c2116cc5-5e80-4799-b3a7-2ef6b9eff729/) [[33.1]](https://consensus.app/papers/reed-barnett-assessing-the-quality-of-biomedical-boolean-search/w:71e4dd2b-8dd2-4d3c-b292-6a0d8c5d39b2/) [[19.3]](https://consensus.app/papers/walz-human-vs-machine-in-medical-search-strategy/w:9fdaa152-b478-4d7e-98c1-479ab322f674/) [[28.3]](https://consensus.app/papers/clark-barton-generative-artificial-intelligence-use-in-evidence/w:182a3495-3275-4bc4-8fee-284218d3756b/). The most important shift is that domain-trained, RL-trained, and RAG-grounded systems are beginning to close that gap and sometimes approach expert-level retrieval, while the biggest open question is whether these gains will hold prospectively across multiple databases, broader topics, and fully reproducible evaluation setups rather than small retrospective benchmarks [[6.1]](https://consensus.app/papers/wang-scells-autobool-reinforcementlearned-llm-for-effective/w:871cff4a-7dd1-4e9b-a842-6b6832fb884c/) [[11.2]](https://consensus.app/papers/budau-finney-empowering-open-mediumsized-generative-language/w:419a6a79-b83d-493a-bd44-ffd07009a981/) [[7.1]](https://consensus.app/papers/chen-liu-medragent-an-automatic-literature-retrieval-and/w:03b1676f-46a5-42f0-94ed-9971095aeb1f/) [[32.3]](https://consensus.app/papers/lai-sousa‐pinto-large-language-models-for-systematic-reviews-were/w:a04ee2c9-3937-45d0-82fc-d25955bc2f35/).
 
_These search results were found and analyzed using Consensus, an AI-powered search engine for research. Try it at https://consensus.app. © 2026 Consensus NLP, Inc. Personal, non-commercial use only; redistribution requires copyright holders’ consent._
 
## References
 
`1.` Wang S, Scells H, Koopman B, Zuccon G. Can ChatGPT Write a Good Boolean Query for Systematic Review Literature Search?. *International ACM SIGIR Conference on Research and Development in Information Retrieval (SIGIR).* 2023. doi:10.1145/3539618.3591703
 
> [1.1] Through a number of extensive experiments on standard test collections for the task, we find that ChatGPT is capable of generating queries that lead to high search precision, although trading-off this for recall. (Body)
 
> [1.2] The ability of ChatGPT to follow complex instructions and generate queries with high precision makes it a valuable tool for researchers conducting systematic reviews, particularly for rapid reviews where time is a constraint and often trading-off higher precision for lower recall is acceptable. (Body)
 
> [1.3] The ability of ChatGPT to follow complex instructions and generate highly precise queries makes it a tool of potential value for researchers conducting systematic reviews, particularly for rapid reviews where time is a constraint and where one can trade off higher precision for lower recall. (Abstract)
 
`2.` De Cassai A, Dost B, Karapınar YE, et al. Evaluating the utility of large language models in generating search strings for systematic reviews in anesthesiology: a comparative analysis of top-ranked journals. *Regional Anesthesia & Pain Medicine.* 2025;51:554-557. doi:10.1136/rapm-2024-106231 · [Access through your institution]([institutional link resolver URL removed])
 
> [2.1] Results: Original search strings demonstrated superior performance with a 65% (IQR: 43%-81%) retrieval rate, which was statistically different from both LLM groups in PubMed retrieved studies (p=0.001). (Abstract)
 
> [2.2] The Meta-Analysis Librarian achieved a superior median retrieval rate to ChatGPT 4o (median, (IQR); 24% (13%-38%) vs 6% (0%-14%), respectively). (Abstract)
 
> [2.3] Conclusion: The findings of this study highlight the significant advantage of using original search strings over LLM-generated search strings in PubMed retrieval studies. (Abstract)
 
`3.` Tam WSW, Tung N, Lee SH, Štiglic G, Huynh T, Tang A. Development and Evaluation of a Generative AI Chatbot for Database Searching in Systematic Review. *Journal of Nursing Scholarship.* 2026;58:e70076-e70076. doi:10.1111/jnu.70076 · [Access through your institution]([institutional LibKey URL removed])
 
> [3.1] In the main sample (1169 studies; median 13.5 studies per SR), the chatbot identified a median of 67.4% of included studies (IQR: 43.1%-88.4%). (Abstract)
 
> [3.2] For evaluation, we randomly sampled 50 Cochrane SRs published in 2024. (Abstract)
 
> [3.3] When limited to indexed studies (n = 1114), retrieval rose to 72.0% (IQR: 46.0%-92.5%). (Abstract)
 
> [3.4] Conclusions: A GAI-based chatbot can rapidly generate SR searches (~67%-72% identification), serving as a useful starting point but not a replacement for expert-led approaches. (Abstract)
 
`4.` Park HW, Shin DM, Kim NW. Quality Evaluation of Generative AI–Based Search Strategies in Systematic Reviews and Comparison of Search Performance with Human Expert (Medical Librarian). *한국의학도서관협회지.* 2025;52:28-47. doi:10.69528/jkmla.2025.52.1.28 · [Access through your institution]([institutional link resolver URL removed])
 
> [4.1] In the performance evaluation, the human expert achieved the highest sensitivity (54.7%), followed by Gemini 2.5 (advanced prompt) at 49.6% and ChatGPT-5 (intermediate prompt) at 46.8%. (Abstract)
 
> [4.2] The derived search strategy was applied to three major academic databases (PubMed, EMBASE, and the Cochrane Library). (Abstract)
 
> [4.3] Its performance was evaluated qualitatively using the PRESS 2015 Evidence-Based Guideline Checklist and quantitatively by calculating sensitivity (recall) and precision. (Abstract)
 
> [4.4] Precision was low (less than 1%) for all groups. (Abstract)
 
> [4.5] As prompt levels advanced, generative AI showed improved structural systematicity in search strategies; however, limitations persisted in the accurate application of database-specific syntax (truncation, field tags) and controlled vocabularies (MeSH/Emtree). (Abstract)
 
> [4.6] Generative AI is a useful auxiliary tool for deriving initial search concepts and expanding natural language terms; however, verification by medical librarians remains essential to ensure appropriate controlled vocabulary use and syntactic accuracy. (Abstract)
 
`5.` Wang S, Scells H, Koopman B, Zuccon G. Reassessing Large Language Model Boolean Query Generation for Systematic Reviews. *International ACM SIGIR Conference on Research and Development in Information Retrieval (SIGIR).* 2025. doi:10.1145/3726302.3730329
 
> [5.1] Our results show that query effectiveness varies significantly across models and prompt designs, with guided query formulation benefiting from well-chosen seed studies. (Abstract)
 
> [5.2] Overall, prompt design and model selection are key drivers of successful query formulation. (Abstract)
 
> [5.3] However, the latter overlooked several key aspects of the original work, including (Abstract)
 
> [5.4] [2023c] but contradicting Staudinger et al. (Conclusion)
 
> [5.5] Boolean query refinement improves precision but often reduces recall, especially for smaller models, which require more attempts to generate valid queries. (Conclusion)
 
> [5.6] Additionally, some models, such as GPT-4o-m, frequently fail to generate valid queries, requiring multiple retries. (Conclusion)
 
> [5.7] As seed selection is post-hoc, we explored combining queries from multiple seeds, which improved recall at the cost of precision, offering a potential method for generating high-recall Boolean queries. (Conclusion)
 
> [5.8] Our findings provide a clearer understanding of LLMs' potential in Boolean query generation and highlight the importance of model- and prompt-specific optimisations. (Abstract)
 
> [5.9] The complex nature of systematic reviews adds to challenges in both developing and reproducing methods but also highlights the importance of reproducibility studies in this domain. (Abstract)
 
`6.` Wang S, Scells H, Koopman B, Zuccon G. AutoBool: Reinforcement-Learned LLM for Effective Automatic Systematic Reviews Boolean Query Generation. *Conference of the European Chapter of the Association for Computational Linguistics.* 2026. doi:10.18653/v1/2026.eacl-long.68
 
> [6.1] Experiments on our new dataset and two established datasets (CLEF TAR and Seed Collection) show that AutoBool significantly out-performs zero-shot/few-shot prompting and matches or exceeds the effectiveness of much larger GPT-based models (e.g., GPT-4o, O3) using smaller backbones. (Abstract)
 
> [6.2] It also approaches effectiveness of expert-authored queries while retrieving 10–16 times fewer documents. (Abstract)
 
`7.` Chen Z, Liu T, Mo Y, et al. MedRAGent: An Automatic Literature Retrieval and Screening System Utilizing Large Language Models with Retrieval-Augmented Generation. *medRxiv.* 2025. doi:10.1101/2025.09.18.25335860
 
> [7.1] Results: Our results showed that MedRAGent achieved an overall precision of 0.0271, recall of 0.8308, and F1-score of 0.0525 in Boolean query construction. (Abstract)
 
> [7.2] The system utilizes the official Medical Subject Headings (MeSH) database to construct precise Boolean queries. (Abstract)
 
`8.` Adam GP, DeYoung J, Paul A, et al. Literature search sandbox: a large language model that generates search queries for systematic reviews. *JAMIA Open.* 2024;7:ooae098-ooae098. doi:10.1093/jamiaopen/ooae098 · [Access through your institution]([institutional LibKey URL removed])
 
> [8.1] Results: The model-generated search queries had median sensitivity of 85% (interquartile range [IQR] 40%-100%) and number needed to read of 1206 citations (IQR 205-5810). (Abstract)
 
> [8.2] We evaluated the models quantitatively using an evaluation dataset of 57 SRs and qualitatively through semi-structured interviews with 8 experienced medical librarians. (Abstract)
 
> [8.3] The interviews suggested that the models lack both the necessary sensitivity and precision to be used without scrutiny but could be useful for topic scoping or as initial queries to be refined. (Abstract)
 
`9.` Nasser F, Trad FS, Mohanna A, Fuleihan GE, Chehab A. Chained Prompting for Better Systematic Review Search Strategies. *International Conference on Foundation and Large Language Models (FLLM).* 2025. doi:10.1109/fllm67465.2025.11391048
 
> [9.1] Evaluation on a subset of the LEADSInstruct dataset demonstrates that the framework attains a 0.9 average recall. (Body)
 
> [9.2] We introduce a Large Language Model (LLM)-based chained prompt engineering framework for the automated development of search strategies in systematic reviews. (Body)
 
> [9.3] These results significantly exceed the performance of existing approaches. (Body)
 
`10.` Gotlib J, Cieślak I, Jaworski M, Panczyk MZ. Evidence-based advanced prompt engineeringin nursing research: quality analysisof ChatGPT-generated Boolean search query. *Pielegniarstwo XXI wieku / Nursing in the 21st Century.* 2025;24:9-19. doi:10.12923/pielxxiw-2025-0002 · [Access through your institution]([institutional LibKey URL removed])
 
> [10.1] The study found that ChatGPT-4omni, using Mixed-Methods prompting, achieved the highest quality scores, whereas ChatGPT-3.5, using zero-shot prompting, is the least effective. (Abstract)
 
`11.` Budau L, Finney R, Ensan F. Empowering open medium-sized generative language models for effective structured search in biomedical systematic reviews. *International Journal of Medical Informatics.* 2026;216:106463-106463. doi:10.1016/j.ijmedinf.2026.106463 · [Access through your institution]([institutional LibKey URL removed])
 
> [11.1] Results: Fine-tuned BioGPT outperforms both traditional TAR models and commercial LLMs across key retrieval metrics. (Abstract)
 
> [11.2] Notably, BioGPT's Recall of 0.1801 on FASS is more than twice that of PubMed-Title and PubMed-Keyword, and exceeds GPT-3.5 Turbo, GPT-4, Gemini-2, and Llama-3. (Abstract)
 
> [11.3] We evaluate performance on two benchmark datasets: CLEF TAR and FASS-BSLR. (Abstract)
 
`12.` Ruksakulpiwat S, Phianhasin L, Benjasirisan C, et al. Assessing the Efficacy of ChatGPT Versus Human Researchers in Identifying Relevant Studies on mHealth Interventions for Improving Medication Adherence in Patients With Ischemic Stroke When Conducting Systematic Reviews: Comparative Analysis. *JMIR mhealth and uhealth.* 2024;12:e51526-e51526. doi:10.2196/51526 · [Access through your institution]([institutional LibKey URL removed])
 
> [12.1] A total of 10 studies were included based on search terms generated by ChatGPT, of which 6 (60%) overlapped with studies identified by human researchers. (Abstract)
 
> [12.2] The precision in accurately identifying relevant studies was higher in human researchers (0.86) than in ChatGPT (0.77). (Abstract)
 
> [12.3] This is consistent with the percentage of relevance, where human researchers (9.8%) demonstrated a higher percentage of relevance than ChatGPT (3%). (Abstract)
 
`13.` Yu F, Kincaide H, Carlson R. An Empirical Study Evaluating ChatGPT 's Performance in Generating Search Strategies for Systematic Reviews. *Proceedings of the Association for Information Science and Technology.* 2024;61:423-434. doi:10.1002/pra2.1039 · [Access through your institution]([institutional LibKey URL removed])
 
> [13.1] This study evaluated the performance of ChatGPT‐3.5 and ChatGPT‐4 in developing search strategies for systematic reviews. (Abstract)
 
> [13.2] However, qualitative feedback from two professional health sciences librarians indicated that ChatGPT‐4 outperformed ChatGPT‐3.5, particularly in suggesting MeSH term inclusion and refining search strategy formulations. (Abstract)
 
> [13.3] Both qualitative and quantitative evaluation results confirmed ChatGPT‐4's superiority. (Abstract)
 
`14.` Staudinger M, Kusa W, Piroi F, Lipani A, Hanbury A. A Reproducibility and Generalizability Study of Large Language Models for Query Generation. *Annual International ACM SIGIR Conference on Research and Development in Information Retrieval in the Asia Pacific Region (SIGIR-AP).* 2024. doi:10.1145/3673791.3698432
 
> [14.1] Our study investigates the replicability and reliability of results achieved using ChatGPT and compares its performance with open-source alternatives like Mistral and Zephyr to provide a more comprehensive analysis of LLMs for query generation. (Abstract)
 
> [14.2] Despite ChatGPT's ability to simplify technical content, its shortcomings in accurately incorporating synonymous terms, organizing search terms, and excluding irrelevant information challenge its reliability. (Abstract)
 
> [14.3] Furthermore, the absence of a filter for randomized clinical trials underscores the necessity for cautious application. (Abstract)
 
`15.` Yao JJ, Lopez RD, Rizk AA, Aggarwal ML, Namdari S. Evaluation of a Popular Large Language Model in Orthopedic Literature Review: Comparison to Previously Published Reviews.. *The archives of bone and joint surgery.* 2025;13:460-469. doi:10.22038/abjs.2025.84896.3874
 
> [15.1] Results: ChatGPT captured a median of 91% (interquartile range, IQR 84%, 94%) of articles in the published systematic reviews. (Abstract)
 
> [15.2] After screening of these abstracts, ChatGPT was able to capture a median of 75% (IQR 70%, 79%) of articles included in the published systematic reviews. (Abstract)
 
> [15.3] On in-depth screening of manuscripts, ChatGPT captured only 55% of target publications; however, this improved to 100% on review of the manuscripts that ChatGPT identified on this step. (Abstract)
 
`16.` Lieberum J, Toews M, Metzendorf M, et al. Large language models for conducting systematic reviews: on the rise, but not yet ready for use—a scoping review. *Journal of Clinical Epidemiology.* 2025;181:111746-111746. doi:10.1016/j.jclinepi.2025.111746 · [Access through your institution]([institutional LibKey URL removed])
 
> [16.1] LLM approaches covered 10 of 13 defined SR steps, most frequently literature search (n=15, 41%), study selection (n=14, 38%), and data extraction (n=11, 30%). (Body)
 
> [16.2] In half of the studies, authors evaluated LLM use as promising (n=20, 54%), one quarter as neutral (n=9, 24%) and one fifth as non-promising (n=8, 22%). (Body)
 
> [16.3] Authors evaluated half of the applications as promising and half as neutral to non-promising, highlighting both potential and limitations. (Discussion)
 
`17.` Picalho AC, De Oliveira GR, Cativelli AS. Inteligência artificial no levantamento bibliográfico em bases de dados científicos. *RDBCI Revista Digital de Biblioteconomia e Ciência da Informação.* 2025;23:e025013-e025013. doi:10.20396/rdbci.v23i00.8678378 · [Access through your institution]([institutional LibKey URL removed])
 
> [17.1] Results: The tests showed a better understanding by ChatGPT compared to the others. (Abstract)
 
> [17.2] Errors were observed in Boolean operators and other advanced search operators. (Abstract)
 
`18.` Gitman V, Maxwell CJ, Gamble J. Enhancing search strategies for systematic reviews on drug Harms: An evaluation of the utility of ChatGPT in error detection and keyword generation. *Computers in Biology and Medicine.* 2025;193:110464-110464. doi:10.1016/j.compbiomed.2025.110464 · [Access through your institution]([institutional LibKey URL removed])
 
> [18.1] Sixteen search strategies used in these reviews were selected each with a single error of omission introduced. (Abstract)
 
> [18.2] Results: ChatGPT identified the introduced errors in all search strategies. (Abstract)
 
> [18.3] Similarly, the mean proportion of keywords recreated by ChatGPT was 49 % using strict matching increasing to 71 % with semantic matching. (Abstract)
 
`19.` Walz J. Human vs. machine in medical search strategy development: a comparative evaluation of ChatGPT-4.1. *Journal of EAHIL.* 2025;21:18-21. doi:10.32384/jeahil21697 · [Access through your institution]([institutional link resolver URL removed])
 
> [19.1] This study examined the potential of generative artificial intelligence, specifically ChatGPT-4.1, to support development of search strategies. (Abstract)
 
> [19.2] Using two Cochrane Review topics as benchmarks, AI-generated MEDLINE strategies were compared to the expert strategies using PRESS (Peer Review of Electronic Search Strategies) criteria. (Abstract)
 
> [19.3] Results show that ChatGPT-4.1 can accurately translate research questions and apply Ovid syntax and Boolean operators, but shows considerable weaknesses in subject heading and text word selection. (Abstract)
 
`20.` Adamidi E, Chatzopoulos S, Vergoulis T. Scientific Knowledge Discovery in the Age of Large Language Models. *arXiv.* 2026;abs/2607.26670. doi:10.48550/arxiv.2607.26670
 
> [20.1] The great majority of the reviewed systems target biomedical and clinical applications, particularly systematic reviews and other evidence-synthesis workflows. (Conclusion)
 
`21.` Xie C, Huang X, Zhengquan D, Huang K, Wang B, Liang H. Evaluating Large Language Models for Query Refinement in Systematic Review Retrieval of Traditional Chinese Medicine. *Current Bioinformatics.* 2026;21. doi:10.2174/0115748936492177260915061800 · [Access through your institution]([institutional link resolver URL removed])
 
> [21.1] Manually constructed search queries served as the reference comparator. (Abstract)
 
> [21.2] Retrieval performance was evaluated using recall, miss rate (1 - recall), precision, and F1 score. (Abstract)
 
> [21.3] results: Results: Compared with manual queries, LLM assisted retrieval achieved higher precision and F1 scores but generally showed slightly lower recall. (Abstract)
 
> [21.4] However, retrieval performance remained sensitive to prompt design, disease context, and model selection. (Abstract)
 
`22.` Spillias S, Tuohy P, Andreotta M, et al. Human-AI collaboration to identify literature for evidence synthesis. *Cell Reports Sustainability.* 2024;1:100132-100132. doi:10.1016/j.crsus.2024.100132 · [Access through your institution]([institutional LibKey URL removed])
 
> [22.1] We evaluate the ability of OpenAI’s ChatGPT to undertake two initial stages of evidence syntheses (searching peer-reviewed literature and screening for relevance) and develop a novel collaborative framework to leverage the best of both human and AI intelligence. (Abstract)
 
> [22.2] Using a scoping review of community-based �sheries management as a case study, we �nd that with substantial prompting, the AI can provide critical insight into the construction and content of a search string. (Abstract)
 
> [22.3] We found that while the AI can be helpful in brainstorming relevant terms and can occasionally provide insight into the structure of a search string, it is unable to provide a useful search string without substantial prompting (at least at the current level of development of ChatGPT). (Discussion)
 
`23.` Rokhshad R, Mohammad FD, Nomani M, Mohammad‐Rahimi H, Schwendicke F. Chatbots for conducting systematic reviews in pediatric dentistry. *Journal of Dentistry.* 2025;158:105733-105733. doi:10.1016/j.jdent.2025.105733 · [Access through your institution]([institutional link resolver URL removed])
 
> [23.1] Five tasks: (1) formulating a PICO question, (2) developing search queries for eight databases, (3) screening studies, (4) extracting data, and (5) assessing the risk of bias (RoB) were assessed. (Abstract)
 
> [23.2] Experts identified 1261 records, compared to 569 (ChatGPT), 285 (Gemini), and 722 (non-experts). (Abstract)
 
`24.` Budau L, Ensan F. Fully Automated Scholarly Search for Biomedical Systematic Literature Reviews. *IEEE Access.* 2024;12:83764-83773. doi:10.1109/access.2024.3405529 · [Access through your institution]([institutional LibKey URL removed])
 
> [24.1] Through different experiments, we illustrate that this model is more effective than basic search models, keyword search over PubMed, and existing methods for crafting Boolean queries using ChatGPT. (Body)
 
> [24.2] We show that the introduced model is even more effective than manual queries in terms of Precision, Recall, NDCG, and MAP at positions 10 and 100, but falls short of the recall that manual queries achieve at position 1000. (Body)
 
> [24.3] We demonstrate that, when three documents are used as seed articles, the introduced model outperforms manual queries in all metrics except Recall@1000, on which its performance is comparable to the performance attained by manual queries. (Body)
 
> [24.4] This table also includes the manual query performance, i.e., the performance of Boolean queries constructed by human experts and run A key feature of SLR study search, which sets it apart from regular ad-hoc search, is the goal of attaining high recall for biomedical research topics. (Body)
 
`25.` AutoBool: An Reinforcement-Learning trained LLM for Effective Automated Boolean Query Generation for Systematic Reviews. *arXiv.org.* 2025;abs/2602.00005. doi:10.48550/arxiv.2602.00005
 
> [25.1] To support this effort, we create and release the largest dataset of its kind: 65 588 topics in total for training and evaluating the task of automatic Boolean query formulation. (Body)
 
> [25.2] Experiments on our new dataset and two established datasets (CLEF TAR and Seed Collection) show that AutoBool significantly outperforms zero-shot/few-shot prompting and matches or exceeds the effectiveness of much larger GPT-based models (e.g., GPT-4o, O3) using smaller backbones. (Body)
 
> [25.3] It also approaches effectiveness of expert-authored queries while retrieving 10-16 times fewer documents. (Body)
 
`26.` Wang Z, Cao L, Danek BP, Jin Q, Lu Z, Sun J. Accelerating clinical evidence synthesis with large language models. *npj Digital Medicine.* 2025;8:509-509. doi:10.1038/s41746-025-01840-7 · [Access through your institution]([institutional LibKey URL removed])
 
> [26.1] For study search, it achieves high recall rates (Ours 0.711-0.834 v.s. Human baseline 0.138-0.232). (Abstract)
 
`27.` Wang Z, Cao L, Jin Q, et al. A foundation model for human-AI collaboration in medical literature mining. *Nature Communications.* 2025;16:8361-8361. doi:10.1038/s41467-025-62058-5 · [Access through your institution]([institutional LibKey URL removed])
 
> [27.1] In study selection, experts using LEADS achieve 0.81 recall vs. 0.78 without, saving 20.8% time. (Abstract)
 
> [27.2] These findings encourage future work on leveraging high-quality domain data to build specialized LLMs that outperform generic models and enhance expert productivity in literature mining. (Abstract)
 
`28.` Clark JM, Barton B, Albarqouni L, et al. Generative artificial intelligence use in evidence synthesis: A systematic review. *Research Synthesis Methods.* 2025;16:601-619. doi:10.1017/rsm.2025.16 · [Access through your institution]([institutional LibKey URL removed])
 
> [28.1] Results: We identified 3,071 unique records, 19 of which were included in our review. (Abstract)
 
> [28.2] When used for (1) searching GenAI missed 68% to 96% (median = 91%) of studies, (2) screening made incorrect inclusion decisions ranging from 0% to 29% (median = 10%); and incorrect exclusion decisions ranging from 1% to 83% (median = 28%), (3) incorrect data extractions ranging from 4% to 31% (median = 14%), (4) incorrect risk-of-bias assessments ranging from 10% to 56% (median = 27%). (Abstract)
 
> [28.3] Conclusion: Our review shows that the current evidence does not support GenAI use in evidence synthesis without human involvement or oversight. (Abstract)
 
`29.` Rashid M, Yi CS, Sathapanasiri T, et al. Role of Generative Artificial Intelligence in Assisting Systematic Review Process in Health Research: A Systematic Review. *Value in Health.* 2025;28:1665-1682. doi:10.1016/j.jval.2025.07.001 · [Access through your institution]([institutional LibKey URL removed])
 
> [29.1] Results: Out of 7418 records screened, 30 studies were included. (Abstract)
 
> [29.2] GAI appears to be effective for participant, intervention, comparator, and outcome formulation and data extraction processes, including complex information. (Abstract)
 
> [29.3] However, because of inconsistent reliability, GAI is not recommended for literature search and study selection as it may retrieve nonrelevant articles and yield inconsistent results. (Abstract)
 
`30.` Fleurence R, Qureshı R, Aggarwal R, et al. The Use of Generative Artificial Intelligence in Systematic Literature Reviews: A Rapid Review of the Literature. *Value in Health.* 2026. doi:10.1016/j.jval.2026.06.012 · [Access through your institution]([institutional LibKey URL removed])
 
> [30.1] Methods: We conducted a PRISMA-adapted rapid evidence assessment of English-language biomedical studies published from November 2022 to July 2025 evaluating GenAI or large language models for SLR tasks, including search strategy development, title/abstract screening, full-text screening, data extraction, risk-of-bias assessment, qualitative synthesis, report writing, and end-to-end review generation. (Abstract)
 
> [30.2] For search strategy development, qualitative synthesis, and report writing, GenAI was most effective as a supportive tool; fully autonomous end-to-end SLR generation was unreliable. (Abstract)
 
> [30.3] Current evidence supports targeted, task-specific adoption with transparent reporting and human oversight, rather than full automation. (Abstract)
 
`31.` Adam GP, Davies MC, Caputo EL, et al. Artificial intelligence tools for evidence synthesis in the biomedical field: A living rapid review and evidence map. *Research Synthesis Methods.* 2026. doi:10.1017/rsm.2026.10118 · [Access through your institution]([institutional LibKey URL removed])
 
> [31.1] We included 134 studies. (Abstract)
 
> [31.2] Search automation tools showed poor recall (median 17%), although human-in-the-loop approaches improved performance. (Abstract)
 
> [31.3] AI tools can meaningfully reduce burden in study design identification and abstract screening but perform inconsistently across other evidence synthesis tasks. (Abstract)
 
`32.` Lai H, Sousa‐Pinto B, Cao C, et al. Large language models for systematic reviews were reported to perform well but rarely with verifiable safeguards: a cross-sectional study. *Journal of Clinical Epidemiology.* 2026;197:112383-112383. doi:10.1016/j.jclinepi.2026.112383 · [Access through your institution]([institutional LibKey URL removed])
 
> [32.1] Results: We identified and included 229 studies comprising 440 empirical tasks. (Abstract)
 
> [32.2] Reporting transparency was moderate, with a mean item score of 0.52 (standard deviation 0.30) on a 0-1 scale, where higher values indicate more complete reporting. (Abstract)
 
> [32.3] Although 60.6% of assessments were rated as having a low risk, key safeguards against overfitting and data leakage were rarely reported; for example, locking the test set before prompt optimization, a basic protection against information leakage, was not reported in 99.8% of tasks. (Abstract)
 
`33.` Reed R, Barnett DJ. Assessing the Quality of Biomedical Boolean Search Strings Generated by Prompted and Unprompted Models Using ChatGPT: A Pilot Study. *Medical Reference Services Quarterly.* 2024;44:31-40. doi:10.1080/02763869.2024.2440848 · [Access through your institution]([institutional LibKey URL removed])
 
> [33.1] Wang et al. also noted a large number of incorrect MeSH terms when using ChatGPT. (Body)
