# Blind grading file: new works

Shuffled (seed 20261211); run labels removed. Grade against the topic's frozen rules.

## SCR: LLM title and abstract screening

### SCR-N001
**Exploring the use of LLMs for the selection phase in systematic literature studies** (2025) DOI: 10.1016/j.infsof.2025.107757
Evidence: abstract (Sol pool works.json)

Systematic literature studies, such as secondary studies, are crucial to aggregate evidence. An essential part of these studies is the selection phase of relevant studies. This, however, is time-consuming, resource-intensive, and error-prone as it highly depends on manual labor and domain expertise. The increasing popularity of Large Language Models (LLMs) raises the question to what extent these manual study selection tasks could be supported in an automated manner. In this manuscript, we report on our effort to explore and evaluate the use of state-of-the-art LLMs to automate the selection phase in systematic literature studies. We evaluated LLMs for the selection phase using two published systematic literature studies in software engineering as ground truth. Three prompts were designed and applied across five LLMs to the studies’ titles and abstracts based on their inclusion and exclusion criteria. Additionally, we analyzed combining two LLMs to replicate a practical selection phase. We analyzed recall and precision and reflected upon the accuracy of the LLMs, and whether the ground truth studies were conducted by early career scholars or by more advanced ones. Our results show a high average recall of up to 98% combined with a precision of 27% in a single LLM approach and an average recall of 99% with a precision of 27% in a two-model approach replicating a two-reviewer procedure. Further the Llama 2 models showed the highest average recall 98% across all prompt templates and datasets while GPT4-turbo had the highest average precision 72%. Our results demonstrate how LLMs could support a selection phase in the future. We recommend a two LLM-approach to archive a higher recall. However, we also critically reflect upon how further studies are required using other models and prompts on more datasets to strengthen the confidence in our presented approach. • Automation of study selection in Systematic Literature Studies using different LLMs. • Recall of up to 98% indicating the usefulness when using LLMs to assist. • Precision of 27% indicates the need for further research when lacking supervision by experienced researchers.

### SCR-N008
**Empirical Evaluation of Open Source Large Language Models for Paper Selection: Are LLMs Trustworthy Tools for Scoping Reviews?** (2026) DOI: 10.1109/saner-c67878.2026.00047
Evidence: OpenAlex get_work, raw/029_OpenAlex_get_work.json

Scoping reviews in software engineering require researchers to assess the relevance of thousands of papers, a task that is time consuming since accuracy is critical for the validity of the review. Therefore, many researchers rely on commercial LLMs or bibliography services APIs to automate large scale screening, but this raises significant concerns regarding data sovereignty, reproducibility, and long term cost. The main goal of this study is to benchmark open source large language models (LLMs) against GPT APIs to evaluate how reliable and accurate they are as local alternatives. This study assesses Mistral v2 (7B) and Llama 3.3(70B) alongside GPT 4.1 across three domains: verbalization methods (9,265 papers), program slicing (5,942 papers), and reactive programming (9,942 papers), to determine their applicability in software engineering scoping reviews. The models are employed in a screening pipeline that performs relevance screening based on paper titles only, to make large scale scoping review feasible. Their outputs are validated against expert reviewers using blind review (without seeing predictions) and informed review, focusing only on disagreements. Results show varying performance across domains and models. Mistral and Llama show different patterns than GPT, with more conservative screening. These findings suggest that properly engineered LLMs provide reproducible and cost effective performance, supporting their integration as reliable alternatives for large scale academic screening.

### SCR-N011
**Can generative AI reliably synthesise literature? exploring hallucination issues in ChatGPT** (2025) DOI: 10.1007/s00146-025-02406-7
Evidence: abstract (Sol pool works.json)

This study evaluates the capabilities and limitations of generative AI, specifically ChatGPT, in conducting systematic literature reviews. Using the PRISMA methodology, we analysed 124 recent studies, focusing in-depth on a subset of 40 selected through strict inclusion criteria. Findings show that ChatGPT can enhance efficiency, with reported workload reductions averaging around 60–65%, though accuracy varies widely by task and context. In structured domains such as clinical research, title and abstract screening sensitivity ranged from 80.6% to 96.2%, while precision dropped as low as 4.6% in more interpretive tasks. Hallucination rates reached 91%, underscoring the need for careful oversight. Comparative analysis shows that AI matches or exceeds human performance in simple screening but underperforms in nuanced synthesis. To support more reliable integration, we introduce the Systematic Research Processing Framework (SRPF) as a guiding model for hybrid AI–human collaboration in research review workflows.

### SCR-N004
**Overcoming high volume and complexity: Developing a large language model-assisted scoping review method for identifying long-term caesarean section outcomes** (2026) DOI: 10.1016/j.annepidem.2026.110319
Evidence: abstract (Sol pool works.json)

BACKGROUND AND OBJECTIVE Rapid growth in medical literature limits traditional systematic review methods, particularly in high-volume fields like maternity care. This paper presents a novel methodological approach using a hybrid workflow that combines Large Language Model (LLM) semantic data extraction with programmatic filtering to automate title and abstract screening. METHODS The workflow was deployed on a high-volume clinical dataset (51,281 records retrieved from six databases) as a validation case study. Google Gemini 1.5-pro and 2.5-flash extracted 12 structured semantic variables, followed by a seven-stage rule-based filtering pipeline to determine eligibility. The workflow's accuracy was validated against a large-scale manual audit. RESULTS The workflow reduced the human manual screening burden by 96%. Validation demonstrated an estimated sensitivity of 89.9% (95% confidence interval; CI 87.3-92.1%), specificity of 96.4% (95% CI 96.2-96.5%), and false negative rate of 0.18% (95% CI 0.09-0.35%), achieving accuracy comparable to dual-human review. Total API expenditure was US$458.73. Subgroup analysis found no change in screening accuracy after changing LLM. DISCUSSION This approach offers a scalable, transparent, cost-effective, and model-agnostic solution for evidence synthesis. By decoupling data extraction from inclusion logic, researchers maintain granular control over eligibility criteria, supporting scalable evidence synthesis and living systematic reviews.

### SCR-N006
**LLMscreen: A Python Package for Systematic Review Screening of Scientific Texts Using Prompt Engineering** (2024) DOI: 10.21203/rs.3.rs-5063165/v1
Evidence: Scite search_literature, raw/025_Scite_search_literature.json

Abstract
        Systematic reviews represent a cornerstone of evidence-based research, yet the process is labor-intensive and time-consuming, often requiring substantial human resources. The advent of Large Language Models (LLMs) offers a novel approach to streamlining systematic reviews, particularly in the title and abstract screening phase. This study introduces a new Python package built on LLMs to accelerate this process, evaluating its performance across three datasets using distinct prompt strategies: single-prompt, k-value setting, and zero-shot. The k-value setting approach emerged as the most effective, achieving a precision of 0.649 and reducing the average error rate to 0.4%, significantly lower than the 10.76% error rate typically observed among human reviewers. Moreover, this approach enabled the screening of 3,000 papers in under 8 minutes, at a cost of only $0.30—an over 250-fold improvement in time and 2,000-fold cost efficiency compared to traditional methods. These findings underscore the potential of LLMs to enhance the efficiency and accuracy of systematic reviews, though further research is needed to address challenges related to dataset variability and model transparency. Expanding the application of LLMs to other stages of systematic reviews, such as data extraction and synthesis, could further streamline the review process, making it more comprehensive and less burdensome for researchers.

### SCR-N002
**Leveraging LLMs for semi-automatic corpus filtration in systematic literature reviews** (n.d.) DOI: 10.1016/j.cag.2026.104537
Evidence: abstract (Sol pool works.json)

The creation of systematic literature reviews (SLR) is critical for analyzing the landscape of a research field and guiding future research directions. However, retrieving and filtering the literature corpus for an SLR is highly time-consuming and requires extensive manual effort, as keyword-based searches in digital libraries often return numerous irrelevant publications. In this work, we propose a pipeline leveraging multiple large language models (LLMs), classifying papers based on descriptive prompts and deciding jointly using a consensus scheme. The entire process is human-supervised and interactively controlled via our open-source visual analytics web interface, LLMSurver, which enables real-time inspection and modification of model outputs. We evaluate our approach using ground-truth data from a recent SLR comprising over 8,000 candidate papers, benchmarking both open and commercial state-of-the-art LLMs from mid-2024 and fall 2025. Results demonstrate that our pipeline significantly reduces manual effort while achieving lower error rates than single human annotators. Furthermore, modern open-source models prove sufficient for this task, making the method accessible and cost-effective. Overall, our work demonstrates how responsible human-AI collaboration can accelerate and enhance systematic literature reviews within academic workflows.

### SCR-N012
**Human versus artificial intelligence: evaluating ChatGPT’s performance in conducting published systematic reviews with meta-analysis in chronic pain research** (2025) DOI: 10.1136/rapm-2024-106358
Evidence: Scite search_literature, raw/025_Scite_search_literature.json

IntroductionArtificial intelligence (AI), particularly large-language models like Chat Generative Pre-Trained Transformer (ChatGPT), has demonstrated potential in streamlining research methodologies. Systematic reviews and meta-analyses, often considered the pinnacle of evidence-based medicine, are inherently time-intensive and demand meticulous planning, rigorous data extraction, thorough analysis, and careful synthesis. Despite promising applications of AI, its utility in conducting systematic reviews with meta-analysis remains unclear. This study evaluated ChatGPT’s accuracy in conducting key tasks of a systematic review with meta-analysis.MethodsThis validation study used data from a published meta-analysis on emotional functioning after spinal cord stimulation. ChatGPT-4o performed title/abstract screening, full-text study selection, and data pooling for this systematic review with meta-analysis. Comparisons were made against human-executed steps, which were considered the gold standard. Outcomes of interest included accuracy, sensitivity, specificity, positive predictive value, and negative predictive value for screening and full-text review tasks. We also assessed for discrepancies in pooled effect estimates and forest plot generation.ResultsFor title and abstract screening, ChatGPT achieved an accuracy of 70.4%, sensitivity of 54.9%, and specificity of 80.1%. In the full-text screening phase, accuracy was 68.4%, sensitivity 75.6%, and specificity 66.8%. ChatGPT successfully pooled data for five forest plots, achieving 100% accuracy in calculating pooled mean differences, 95% CIs, and heterogeneity estimates (I2score and tau-squared values) for most outcomes, with minor discrepancies in tau-squared values (range 0.01–0.05). Forest plots showed no significant discrepancies.ConclusionChatGPT demonstrates modest to moderate accuracy in screening and study selection tasks, but performs well in data pooling and meta-analytic calculations. These findings underscore the potential of AI to augment systematic review methodologies, while also emphasizing the need for human oversight to ensure accuracy and integrity in research workflows.

### SCR-N003
**Cal-X: Enhancing Systematic Review Screening with LLMs and Next-Token Likelihood Calibration** (n.d.) DOI: 10.1109/fllm67465.2025.11391146
Evidence: OpenAlex get_work, raw/027_OpenAlex_get_work.json

Automating the literature screening stage of systematic reviews can substantially reduce time and costs while maintaining the quality standards required for reliable evidence synthesis. Although Large Language Models (LLMs) have shown promise for this task, most existing approaches fail to consistently achieve sensitivity above 99%, the threshold required to replace human screening in high-quality reviews. This study introduces CAL-X, a screening algorithm that employs an LLM for initial binary classification of candidate studies, followed by next-token-likelihood (NTL)–based reclassification to optimize sensitivity. Integrated into the systematic review workflow as a pre-filtration system, it retains studies that cannot be confidently excluded for human screening, thereby minimizing the risk of missing relevant studies while still significantly reducing workload.CAL-X was calibrated using data from 13 published systematic reviews and evaluated on 17 additional reviews from diverse domains. Across all evaluation datasets, CAL-X achieved average sensitivity targets of 95%, 98%, and 99%. At 99% sensitivity, the algorithm reduced workload by 20.84% on average, while calibration to 95% sensitivity yielded a 43.70% reduction. Compared to the 5-tier baseline algorithm proposed previously, CAL-X demonstrated greater adaptability and, depending on the chosen threshold, achieved higher sensitivity, greater workload reduction, or both. Generalizability and reliability remain a challenge, as sensitivity targets were not met in some cases and workload reduction varied with dataset characteristics. The findings presented in this study show that calibration toward high sensitivity through NTL is feasible but not yet ready for real-world application.

### SCR-N005
**Assessing the performance of large language models in literature screening for pharmacovigilance: a comparative study** (2024) DOI: 10.3389/fdsfr.2024.1379260
Evidence: Scite search_literature, raw/025_Scite_search_literature.json

Pharmacovigilance plays a crucial role in ensuring the safety of pharmaceutical products. It involves the systematic monitoring of adverse events and the detection of potential safety concerns related to drugs. Manual literature screening for pharmacovigilance related articles is a labor-intensive and time-consuming task, requiring streamlined solutions to cope with the continuous growth of literature. The primary objective of this study is to assess the performance of Large Language Models (LLMs) in automating literature screening for pharmacovigilance, aiming to enhance the process by identifying relevant articles more effectively. This study represents a novel application of LLMs including OpenAI’s GPT-3.5, GPT-4, and Anthropic’s Claude2, in the field of pharmacovigilance, evaluating their ability to categorize medical publications as relevant or irrelevant for safety signal reviews. Our analysis encompassed N-shot learning, chain-of-thought reasoning, and evaluating metrics, with a focus on factors impacting accuracy. The findings highlight the promising potential of LLMs in literature screening, achieving a reproducibility of 93%, sensitivity of 97%, and specificity of 67% showcasing notable strengths in terms of reproducibility and sensitivity, although with moderate specificity. Notably, performance improved when models were provided examples consisting of abstracts, labels, and corresponding reasoning explanations. Moreover, our exploration identified several potential contributing factors influencing prediction outcomes. These factors encompassed the choice of key words and prompts, the balance of the examples, and variations in reasoning explanations. By configuring advanced LLMs for efficient screening of extensive literature databases, this study underscores the transformative potential of these models in drug safety monitoring. Furthermore, these insights gained from this study can inform the development of automated systems for pharmacovigilance, contributing to the ongoing efforts to ensure the safety and efficacy of pharmacovigilance products.

### SCR-N009
**Knowledge Synthesis Review Framework: Task-Level Benchmarking of LLM-Based Systems for Multi-Source Evidence Synthesis** (2026) DOI: 10.48550/arxiv.2608.12741
Evidence: Scite search_literature, raw/025_Scite_search_literature.json

Evidence in rapidly evolving fields is fragmented across academic studies, industry reports, policy documents, and media sources that differ in quality, structure, and purpose, making timely synthesis difficult. Large language models (LLMs) may accelerate this work, but their reliability across the distinct cognitive tasks of a review remains uncertain. We introduce the Knowledge Synthesis Review (KSR), a human-in-the-loop framework that decomposes evidence synthesis into screening, extraction, analysis, and synthesis, benchmarks LLM-based systems on each task against expert reference standards, and routes each task to the best-performing system under continuous expert validation. We evaluated GPT-5, Claude Sonnet 4, Gemini 2.5 Pro, and NotebookLM on a 244-document benchmark subset drawn from a 1,893-document corpus on AI and work spanning four source types, against a gold standard with high inter-rater reliability (92.2% agreement, 𝜅 = 0.80). No system led on all tasks. Claude Sonnet 4 achieved the highest screening accuracy (82.8%) and GPT-5 the highest recall (91.8%) at the expense of lower specificity. Extraction exceeded 90% agreement for titles and sources but degraded in author and reference fields. Performance declined most in interpretive analysis and cross-source synthesis, where expert judgment remained essential. A contamination check on post-cutoff documents showed no evidence that prior exposure inflated results. Applied to the full corpus, the routed workflow surfaced cross-source asymmetries and blind spots that single-source synthesis would miss, including worker well-being, small firms, and the Global South. KSR offers a transparent, auditable, model-agnostic framework for governing LLM assistance in research synthesis while preserving human accountability.

### SCR-N007
**From Automation to Validation: Assessing Human–LLM Agreement in Systematic Reviews of Venture Capital Investment Strategies** (2026) DOI: 10.1109/sami68106.2026.11420449
Evidence: OpenAlex get_work, raw/028_OpenAlex_get_work.json

The exponential expansion of venture capital (VC) research has amplified the need for scalable, reproducible evidence-synthesis methods. Large Language Models (LLMs) can automate title-and-abstract screening, yet their reliability compared with expert reviewers remains uncertain. Building upon our previous CINTI 2025 study, which explored prompt and model effects on LLM-assisted screening, this paper advances from automation toward validation by introducing a human-verified gold standard. Using 246 manually classified VC records, four deep-semantic model executions (ChatGPT and Claude via API and web) were evaluated against human inclusion decisions. The ensemble achieved 61 % overall accuracy, precision = 70.6 %, recall = 93.3 %, and Cohen’s κ = 0.72, indicating substantial agreement. Cases of full model unanimity (YYYY or NNNN) reached 88–98 % alignment with human judgments, while mixed outputs showed only ≈ 10 % reliability. These results confirm that LLMs can effectively support systematic screening when consensus and uncertainty are properly managed. The findings establish agreement strength as a quantitative reliability proxy and provide an empirical benchmark for hybrid human–AI review workflows in venture-capital evidence synthesis.

### SCR-N010
**Cost-Efficient Large Language Model-Assisted Title and Abstract Screening for Systematic Reviews: Method Evaluation and Validation** (2026) DOI: 10.21203/rs.3.rs-10909832/v1
Evidence: Scite search_literature, raw/025_Scite_search_literature.json

Abstract
                Background
 The yearly number of publications in many fields, including research on potential health effects of electromagnetic fields (EMF), has steadily risen, making systematic reviews (SRs) increasingly laborious. Automating the title and abstract screening phase using large language models (LLMs) is a promising solution. However, prior studies have underexplored structured LLM workflows, including explicit reasoning outputs, few-shot prompting, and task-decomposition.
Methods
 We systematically devised and evaluated multiple LLM-based workflows using both open-source and proprietary models. The most promising workflows were validated on eight independent SR datasets, focusing on EMF and non-EMF research domains. Workflows were designed to elicit PECOS-wise decisions with explicit reasoning, and record-level verdicts were derived using deterministic decision rules.
Results
 Three workflows, one based on an open-source (llama3.3:70b) and two based on proprietary LLMs, achieved high sensitivity while substantially reducing manual screening effort. The proprietary LLM gpt-4.1-mini embedded in a few-shot workflow with PECOS-wise reasoning, reached a pooled sensitivity of 96.4% (95% CI: 94.8%–97.6%) with a workload reduction of 80.4% (95% CI: 63.7%–90.5%) at an approximate batch API cost of $1.0 per 1,000 records. Overall, small “mini” models performed competitively, demonstrating cost-efficient and resource-friendly applicability.
Conclusions
 Carefully selected LLM workflows implementing few-shot prompting and explicit PECOS-wise reasoning can achieve near-human sensitivity while substantially reducing manual screening effort. These findings provide a transparent and versatile framework for AI-assisted literature screening in systematic reviews, although further optimisation is needed to improve specificity, with executable code for the best workflows available at https://github.com/openbfs/ai-sr-litscreen.

## BOOL: LLM-generated Boolean search strategies

### BOOL-N008
**Streamlining evidence based clinical recommendations with large language models** (2025) DOI: 10.1038/s41746-025-02273-y
Evidence: OpenAlex get_work, raw/035_OpenAlex_get_work.json

Clinical evidence underpins informed healthcare decisions, yet integrating it into real-time practice remains challenging due to intensive workloads, complex procedures, and time constraints. This study presents Quicker, an LLM-powered system that automates evidence synthesis and generates clinical recommendations following standard guideline development workflows. Quicker delivers an end-to-end pipeline from clinical questions to recommendations and supports customized decision-making through integrated tools and interactive interfaces. To evaluate how closely Quicker can reproduce guideline development processes, we constructed Q2CRBench-3, a benchmark derived from guideline development records for three diseases. Experiments show that Quicker produces precise question decomposition, expert-aligned retrieval, and near-comprehensive screening. Quicker assistance improved the accuracy of extracted study data, and its recommendations were more comprehensive and coherent than clinician-written ones. In system-level testing, Quicker working with one participant reduced recommendation development to 20-40 min. Overall, the findings demonstrate Quicker's potential to enhance the speed and reliability of evidence-based clinical decision-making.

### BOOL-N003
**Automatic Boolean Query Formulation for Systematic Review Literature Search** (2020) DOI: 10.1145/3366423.3380185
Evidence: abstract (Sol pool works.json)

Formulating Boolean queries for systematic review literature search is a challenging task. Commonly, queries are formulated by information specialists using the protocol specified in the review and interactions with the research team. Information specialists have in-depth experience in how to formulate queries in this domain, but may not have in-depth knowledge about the reviews’ topics. Query formulation requires a significant amount of time and effort, and is performed interactively; specialists repeatedly formulate queries, attempt to validate their results, and reformulate specific Boolean clauses. In this paper, we investigate the possibility of automatically formulating a Boolean query from the systematic review protocol. We propose a novel five-step approach to automatic query formulation, specific to Boolean queries in this domain, which approximates the process by which information specialists formulate queries. In this process, we use syntax parsing to derive the logical structure of high-level concepts in a query, automatically extract and map concepts to entities in order to perform entity expansion, and finally apply post-processing operations (such as stemming and search filters). Automatic query formulation for systematic review literature search has several benefits: (i) it can provide reviewers with an indication of the types of studies that will be retrieved, without the involvement of an information specialist, (ii) it can provide information specialists with an initial query to begin the formulation process, and (iii) it can provide researchers that perform rapid reviews with a method to quickly perform searches.

### BOOL-N005
**Systematic Literature Review Search Query Refinement Pipeline: Incremental Enrichment and Adaptation** (2022) DOI: 10.1007/978-3-031-07472-1_8
Evidence: abstract (Sol pool works.json)

Empirical evaluations with 10 SLR datasets showed our approach to achieve comparable performance to that of queries manually composed by SLR authors.

### BOOL-N001
**Leveraging prompt-driven generative AI for systematic reviews in digital psychiatry** (n.d.) DOI: 10.1371/journal.pdig.0001666
Evidence: OpenAlex get_work, raw/036_OpenAlex_get_work.json

The scale and pace of evidence generation in digital psychiatry increasingly exceed the capacity of traditional systematic literature review (SLR) methods. Large language models (LLMs) are gaining traction in evidence synthesis, yet limited guidance exists for integrating generative AI into transparent, reproducible SLR workflows. To develop and evaluate a prompt-driven, modular decision-making framework for adaptable SLR workflows in digital psychiatry, and to compare stage-matched performance relative to a consensus-based human reference process. We conducted a mixed-methods, stage-matched comparative evaluation of three GPT-5 mode variants (Auto, Agent, and Deep Research) against a consensus-based human-led SLR workflow using a registered digital psychiatry review (PROSPERO CRD42025648122) as a case example. Nine SLR tasks were implemented within the ChatGPT interface using structured RISEN prompts: preliminary searches; research question, eligibility criteria, and search strategy development; article screening; data extraction; article summarization; critical appraisals; and descriptive results synthesis. Performance was evaluated using task-specific assessments of accuracy, sensitivity, specificity, inter-rater agreement, reporting compliance, hallucination monitoring, and workflow feasibility. All GPT-5 mode variants were feasible across SLR stages, although performance varied by task and mode. No fabricated study-level content was identified during structured hallucination auditing. Auto mode performed best for structured rule-based tasks requiring efficiency and implementation-ready outputs (e.g., eligibility criteria). Agent mode excelled in conceptual integration and interpretive tasks (e.g., research question generation, critical appraisals, descriptive synthesis). Deep Research mode most closely approximated human reasoning for higher-order synthesis tasks, performing best in full-text article screening, article summarization, and narrative synthesis. Prompt-driven LLM workflows are feasible and semi-efficacious for selected SLR tasks in digital psychiatry when deployed within a modular, human-in-the-loop decision-support framework. Findings support task-specific deployment of an adaptable modular framework, enabling healthcare researchers and clinicians to modify LLM workflows according to methodological appropriateness, confidence in performance, and institutional review practices.

### BOOL-N004
**Refining Boolean queries to identify relevant studies for systematic review updates** (2020) DOI: 10.1093/jamia/ocaa148
Evidence: OpenAlex get_work, raw/037_OpenAlex_get_work.json

OBJECTIVE: Systematic reviews are important in health care but are expensive to produce and maintain. The authors explore the use of automated transformations of Boolean queries to improve the identification of relevant studies for updates to systematic reviews. MATERIALS AND METHODS: A set of query transformations, including operator substitution, query expansion, and query reduction, were used to iteratively modify the Boolean query used for the original systematic review. The most effective transformation at each stage is identified using information about the studies included and excluded from the original review. A dataset consisting of 22 systematic reviews was used for evaluation. Updated queries were evaluated using the included and excluded studies from the updated version of the review. Recall and precision were used as evaluation measures. RESULTS: The updated queries were more effective than the ones used for the original review, in terms of both precision and recall. The overall number of documents retrieved was reduced by more than half, while the number of relevant documents found increased by 10.3%. CONCLUSIONS: Identification of relevant studies for updates to systematic reviews can be carried out more effectively by using information about the included and excluded studies from the original review to produce improved Boolean queries. These updated queries reduce the overall number of documents retrieved while also increasing the number of relevant documents identified, thereby representing a considerable reduction in effort required by systematic reviewers.

### BOOL-N006
**Automated MeSH term suggestion for effective query formulation in systematic reviews literature search** (2022) DOI: 10.1016/j.iswa.2022.200141
Evidence: abstract (Sol pool works.json)

High-quality medical systematic reviews require comprehensive literature searches to ensure the recommendations and outcomes are sufficiently reliable. Indeed, searching for relevant medical literature is a key phase in constructing systematic reviews and often involves domain (medical researchers) and search (information specialists) experts in developing the search queries. Queries in this context are highly complex, based on Boolean logic, include free-text terms and index terms from standardised terminologies (e.g., the Medical Subject Headings (MeSH) thesaurus), and are difficult and time-consuming to build. The use of MeSH terms, in particular, has been shown to improve the quality of the search results. However, identifying the correct MeSH terms to include in a query is difficult: information experts are often unfamiliar with the MeSH database and unsure about the appropriateness of MeSH terms for a query. Naturally, the full value of the MeSH terminology is often not fully exploited. This article investigates methods to suggest MeSH terms based on an initial Boolean query that includes only free-text terms. In this context, we devise lexical and pre-trained language models based methods. These methods promise to automatically identify highly effective MeSH terms for inclusion in a systematic review query. Our study contributes an empirical evaluation of several MeSH term suggestion methods. We further contribute an extensive analysis of MeSH term suggestions for each method and how these suggestions impact the effectiveness of Boolean queries.

### BOOL-N009
**Uso do ChatGPT em Revisões Sistemáticas da Literatura: preenchimento do protocolo de pesquisa** (2023) DOI: 10.22477/vi.widat.19
Evidence: OpenAlex get_work, raw/038_OpenAlex_get_work.json

Introdução: Desde seu lançamento o ChatGPT 3 (Generative Pretrained Transformer), uma Inteligência artificial generativa, do tipo texto para texto, passou a ser testado e aplicado em diversos contextos, inclusive no contexto científico. Objetivos: A presente pesquisa tem como objetivo verificar as potenciais contribuições do ChatGPT para o preenchimento do protocolo de pesquisa de Revisões Sistemáticas da Literatura (RSL). Metodologia: Como método, foi realizada uma pesquisa empírica e comparativa, partindo da elaboração de três diferentes tipos de prompt: simples, detalhado e detalhado com exemplo. Resultados: Como resultados observou-se que foram gerados modelos diferentes de protocolos, inclusive quando uma segunda solicitação foi feita utilizando um mesmo prompt. Observou-se ainda oscilação entre os campos apresentados, principalmente os campos: objetivos, processo de seleção, estratégia de busca e formulário de extração. A presença ou ausência desses campos ocorre em diferentes respostas. Conclui-se que existem limitações ao uso do ChatGPT para o preenchimento de protocolos de pesquisa, entretanto, essas limitações podem ser minimizadas com a apresentação de um modelo de protocolo predefinido. Conclusão: Conclui-se ainda que a familiaridade do pesquisador tanto com o preenchimento de protocolos de pesquisa como com a temática que circunda a RSL também pode contribuir para minimizar essas limitações.

### BOOL-N010
**Large language models vs. conventional search in identifying delirium guidelines for a scoping review** (2026) DOI: 10.1186/s12874-026-02941-x
Evidence: Scite search_literature, raw/025_Scite_search_literature.json

Background
     

      A literature search of information sources is a key methodological step for evidence synthesis, including scoping reviews. This study compares the performance of large language models with conventional systematic literature search methods in identifying published delirium clinical practice guidelines.
     



      Methods
     

      Comparative study using parallel searches. Four large language models (ChatGPT, Google Gemini, Claude and Grok) were queried using structured prompts, with results assessed for precision, sensitivity, and efficiency, versus a conventional systematic literature search using established bibliographic databases and grey literature sources.
     



      Results
     

      Large language models sourced 17 of the 45 guidelines identified through a comparable conventional search, missing 28, but also identified two guidelines not found through the conventional search. The sensitivity of individual large language models ranged from 9% to 29%, using the conventional search as a reference standard. Of the 19 guidelines retrieved through large language models, 63% were deemed high quality, compared with 56% identified through the conventional search. Precision of individual large language models varied from 22% to 60%, far exceeding the precision of the conventional search (1.7%). Large language model-based searches required substantially less execution time compared to conventional methods.
     



      Conclusions
     

      While large language models have a significantly lower yield in retrieving clinical guidelines compared to the conventional search, their efficiency, along with their capacity to identify some unique articles, suggests a possible role in complementing conventional search methods in scoping reviews.
     



      Supplementary Information
     

      The online version contains supplementary material available at
      
       https://doi.org/10.1186/s12874-026-02941-x
      
      .

### BOOL-N002
**Automatic Boolean Query Refinement for Systematic Review Literature Search** (2019) DOI: 10.1145/3308558.3313544
Evidence: abstract (Sol pool works.json)

In the medical domain, systematic reviews are a highly trustworthy evidence source used to inform clinical diagnosis and treatment, and governmental policy making. Systematic reviews must be complete in that all relevant literature for the research question of the review must be synthesised in order to produce a recommendation. To identify the literature to screen for inclusion in systematic reviews, information specialists construct complex Boolean queries that capture the information needs defined by the research questions of the systemic review. However, in the quest for total recall, these Boolean queries return many non relevant results. In this paper, we propose automatic methods for Boolean query refinement in the context of systematic review literature retrieval with the aim of alleviating this high-recall, low-precision problem. To do this, we build upon current literature and define additional semantic transformations for Boolean queries in the form of query expansion and reduction. Empirical evaluation is done on a set of real systematic review queries to show how our method performs in a realistic setting. We found that query refinement strategies produced queries that were more effective than the original in terms of six information retrieval evaluation measures. In particular, queries were refined to increase precision, while maintaining, or even increasing, recall - this, in turn, translates into both time and cost savings when creating laborious and expensive systematic reviews.

### BOOL-N007
**Adaptive search query generation and refinement in systematic literature review** (2023) DOI: 10.1016/j.is.2023.102231
Evidence: abstract (Sol pool works.json)

Empirical evaluations with 10 SLR datasets showed our approach to achieve comparable performance to that of queries manually composed by SLR authors.

## WTP: Willingness to pay for academic library services

### WTP-N014
**Methodological influences on ecosystem valuation: a systematic review of contingent valuation studies** (2024) DOI: 10.1080/21606544.2024.2305964
Evidence: OpenAlex get_work, raw/031_OpenAlex_get_work.json

The contingent valuation method (CVM) has long been criticised for its capability in predicting the value of public goods. Split-sample studies are conducted to assess the effects of research methodologies on economic value estimation. However, there is a lack of literature that comprehensively reviews the previous works. This study addresses this knowledge gap by identifying the effect of questionnaire design and survey methods on CVM outcomes, focusing on ecosystem valuation. The preferred Reporting Items for Systematic Reviews and Meta-Analyses (PRISMA) framework is adopted, and 74 previous studies are included, gathering 100 observations. The findings reveal that questionnaire design elements such as providing more detailed information, using hypothetical payments, incorporating additional questions, applying a more extensive scope of the conservation programme, and utilising dichotomous choice questions positively influence the mean willingness to pay (WTP). Regarding survey methods, results show that active users of the ecosystem exhibit higher WTP than non-users, and direct interaction with the respondents yields higher WTP outcomes. This study signifies how research methodology choices influence economic values derived from CVM, highlighting the importance of considering survey bias and aiding the development of a more effective survey instrument.

### WTP-N007
**Valuing the benefits of public libraries** (2004) DOI: 10.1016/j.infoecopol.2004.05.003
Evidence: abstract (Sol pool works.json)

Estimates of WTA among non-protesters are higher than estimates of WTP but only by a factor of about 4.

### WTP-N002
**Economics of Information Resource Utilization: Applied Research in the Academic Community.** (1995) DOI: none
Evidence: abstract (Sol pool works.json)

Use and cost of two fee-based search services, U-SEARCH and IRS (Information Retrieval Services), are compared.
in general, there appears a greater willingness on the part of the user to invest time and physical effort, with the possibility of error or omission, rather than spend money for a fast, sure, guaranteed product.

### WTP-N011
**The role of academic libraries in facilitating postgraduate students research** (2010) DOI: none
Evidence: Consensus quotations, raw/022_Consensus_get_thread.json

Passages quoted by Consensus: Data was collected from 375 randomly selected postgraduate students in four Malaysian public universities. | The findings show that the majority (90.1%) of respondents acknowledged the important role of library in facilitating research, and 72.5% of the respondents were satisfied with the current role being played by the libraries. | This study examines postgraduate students’ views on the role of the academic library services in facilitating their research and their satisfaction with the sources and services currently provided. | However, certain areas needed to be improved such as longer opening hours for physical visits, in spite of the facilities for remote access assistance for supporting students’ research.

### WTP-N012
**Charging users for interlibrary loans in UK university libraries ‐ a new survey** (1999) DOI: 10.1108/02641619910255838
Evidence: Scite search_literature, raw/025_Scite_search_literature.json

This survey is a follow-up to one undertaken in 1994. The aim was to discover latest library practice regarding charging and other related issues for interlibrary loans in UK university libraries. Of the 325 questionnaires sent, 170 (52 per cent) responded and of those, 120 libraries (70 per cent) provided an ILL service. A total of 117 libraries from 120 gave details on their ILL charging policy, with 76 libraries from the 117 (65 per cent) charging and a small number regulating ILLs on a quota system. Only a handful of libraries which currently do not charge have plans to or are considering doing so in the near future. The most popular charges made to groups of users were £1 per request to students and staff and £7-£10 to externals. Where a flat rate per request was in operation, the most common charges were £5, £1 and £2, respectively. The use of electronic sources is playing an increasingly important role in document delivery, with bibliographical databases encouraging demand for requests, full-text databases (especially in particular subject areas such as business information) allowing access to articles from journal titles to which the library does not subscribe and the use of electronic documents also for items not held locally.

### WTP-N003
**Gauging Academic Unit Perceptions of Library Services During a Transition in University Budget Models** (2024) DOI: 10.18438/eblip30379
Evidence: OpenAlex get_work, raw/043_OpenAlex_get_work.json

Objective – Beginning in Fiscal Year 2023, a university initiated a multi-year transition to an incentive-based budget model, under which the University Libraries budget would eventually be dependent upon yearly contributions from colleges. Such a change could result in the colleges having a more profound interest in library services and resources. In anticipation of any changes in thoughts and perceptions on existing University Libraries services, researchers crafted a survey for administrators, faculty, and staff focused on academic units related to the health sciences. The collected information would inform library budget decisions with the goal of optimizing support for research and educational interests. Methods – An acquisitions and collection management librarian, electronic resources librarian, two health science liaisons, and a staff member reviewed and considered distributing validated surveys to health science faculty, staff, and administrators. Ultimately, researchers concluded that a local survey would allow the University Libraries to address health science community needs and gauge use of library services. In late October 2022, the researchers obtained Institutional Review Board approval and distributed the online survey from mid-November to mid-December 2022. Results – This survey collected 112 responses from health science administrators, faculty, and staff. Many faculty and staff members had used University Libraries services for more than 16 years. By contrast, most administrators started using the library within the past six years. Cost-share agreements intrigued participants as mechanisms for maintaining existing subscriptions or paying for new databases and e-journals. Most participants supported improving immediate access to full-text articles instead of relying on interlibrary loans. Participants desired to build upon existing knowledge of Open Access publishing. Results revealed inefficiencies in how the library communicates changes in collections (e.g., journals, books) and services. Conclusion – A report of the study findings sent to library administration fulfilled the research aim to inform budget decision making. With the possibility of reduced funds under the new internal budgeting model to both academic programs and the library, the study supports consideration of internal cost-sharing agreements. Findings exposed the lack of awareness of the library’s efforts at decision making transparency, which requires exploration of alternative communication methods. Research findings also revealed awareness of Open Educational Resources and Open Access publishing as areas that deserve heightened promotional efforts from librarians. Finally, this local survey and methodology provides a template for potential use at other institutions.

### WTP-N013
**The contingent valuation method in public libraries** (2008) DOI: 10.1177/0961000608089343
Evidence: Scite search_literature, raw/025_Scite_search_literature.json

This study aims to present a new model measuring the economic value of public libraries, combining the dissonance minimizing (DM) and information bias minimizing (IBM) format in the contingent valuation (CV) surveys. The possible biases which are tied to the conventional CV surveys are reviewed. An empirical study is presented to compare the model with the conventional CVM and DM +IBM format. A cost—benefit analysis is used as a tool to determine if the benefit of public libraries outweighs the cost incurred in providing the services. The study conducts a case study in a public library to demonstrate how public libraries could apply the approach to their local studies.

### WTP-N008
**The Comparative Study of Public Library Valuation Using CVM: Case of the Payment Vehicles** (2012) DOI: 10.3743/kosim.2012.29.2.173
Evidence: OpenAlex get_work, raw/044_OpenAlex_get_work.json

본 연구는 도서관의 가치측정에 일반적으로 사용하고 있는 CVM(Contingent Valuation Method) 설계 시 필요한 지불수단이 가치금액에 미치는 영향을 분석하기 위해 수행되었다. CVM은 가상의 상황, 질문 유형, 지불 수단 등 다양한 세부적인 설계에 따라 측정값의 편의가 발생하기 때문에 이에 대한 검증이 요구되는데 특히, 지불수단은 해당 재화의 가치를 표현하는 메카니즘으로 가치에 큰 영향을 미친다. 이에 세금, 기부금, 이용요금이라는 세 가지 유형의 지불수단으로 동일한 공공도서관의 이용가치를 측정하였다. 측정 결과, 기부금은 개인이 월 14,542.3원을 지불할 의향을 보여 가장 높은 가치를 나타냈고 세금은 8,577.5원 지불의향이 있는 것으로 나타났다. 이용요금은 1회 방문에 1,612.7원을 지불할 의향이 있어 가장 낮게 측정되었으나 이를 월 단위로 할 경우 세금과 유사한 수준으로 나타났다.

### WTP-N001
**Characteristics of Interlibrary Loan Usage in the Small College Library** (1991) DOI: 10.1300/j472v01n02_08
Evidence: abstract (Sol pool works.json)

A key component of modern librarianship is resource sharing. This report is concerned with the characteristics of users of interlibrary loan at one small college library. Some of the factors examined include the number of students and faculty who use ILL, the general subject areas they request, and their willingness to pay for those materials. Student requests, in particular, were reviewed using a variety of factors. Included were class standing, type of material requested, number of items received, and trends in usage throughout the year. The findings indicate that seniors were the predominant student users, that materials in the sciences were most commonly asked for, and that periodicals were requested more often than books. The evidence also lends credence to the idea that faculty support of ILL is important if it is to be an integral part of the library's programs.

### WTP-N010
**Measuring Students' Preferences for Reference Service: A Conjoint Analysis** (1980) DOI: 10.1086/600961
Evidence: OpenAlex get_work, raw/032_OpenAlex_get_work.json

This paper gives an example of the application of a marketing technique, conjoint analysis, to the measurement of students' preferences for reference service in a university library. Numerical values for a number of levels of reference service are derived from students' rankings of sixteen possible combinations of service. The resulting utilities are then employed in a user-choice simulation to predict which service patterns would be preferred. The conjoint-analysis technique appears to be a potentially useful method for relating library services to user requirements.

### WTP-N006
**Evaluation ex-ante du service offert par le RFId à la bibliothèque** (2009) DOI: none
Evidence: abstract (Sol pool works.json)

The survey, carried out amongst 347 library users residing in Luxembourg, demonstrates user‟s willingness to pay in order to benefit of this service.
It can be estimated at next 29EUR per year.

### WTP-N005
**Assessing the economic value of academic libraries: a case study in the University of Lisbon** (2019) DOI: none
Evidence: abstract (Sol pool works.json)

The main aim of this paper is to calculate the tangible value in monetary terms of certain services of two libraries of the University of Lisbon.
The cost-benefit value is also calculated, that is, the return on investment, the relationship between the total economic benefit of these indicators and the total resources invested in the library according to these indicators.

### WTP-N004
**Revenue generation in libraries: A systematized review** (2022) DOI: 10.1177/02666669221147249
Evidence: OpenAlex get_work, raw/042_OpenAlex_get_work.json

Many libraries are currently facing challenges in obtaining sufficient financial support to continue and develop their services. Libraries around the world employed new strategies for overcoming this issue by adopting various revenue generation and marketing activities. This study is a systematized review conducted on revenue generation methods used in different types of libraries. To identify the relevant studies, two authors independently searched scholarly databases including Medline, Web of Science, Emerald, Science Direct, ERIC, ProQuest, Scopus, LISTA, PubMed Central, and Google Scholar search engine for published articles from 1995 to 2020. Articles were selected based on the inclusion and exclusion criteria. In total, 3461 articles were retrieved from which 56 were included for final analysis. This study identified 10 main categories with 75 sub-categories as different types of revenue generation methods suggested or used by various libraries around the world. Academic and public libraries were mostly reported in the reviewed articles as using different types of revenue generation. The most commonly used methods in libraries for revenue generation were public or governmental financial aid and receiving fees for providing services. The use of social networks, web space, and utilizing e-commerce principles were identified as the newest revenue-generating method, which were being implemented and developed in some public and academic libraries. Budget plays an important role in keeping library resources and services active and up to date. Therefore, discovering new opportunities for marketing and fundraising, as well as showing the value and return on investment of libraries is very important. Adopting and using methods introduced in this paper for revenue generation can help libraries to overcome some of their financial challenges well into the future.

### WTP-N009
**The criterion validity of willingness to pay methods: A systematic review and meta-analysis of the evidence** (2019) DOI: 10.1016/j.socscimed.2019.04.015
Evidence: abstract (Sol pool works.json)

BACKGROUND: The contingent valuation (CV) method is used to estimate the willingness to pay (WTP) for services and products to inform cost benefit analyses (CBA). A long-standing criticism that stated WTP estimates may be poor indicators of actual WTP, calls into question their validity and the use of such estimates for welfare evaluation, especially in the health sector. Available evidence on the validity of CV studies so far is inconclusive. We systematically reviewed the literature to (1) synthesize the evidence on the criterion validity of WTP/willingness to accept (WTA), (2) undertake a meta-analysis, pooling evidence on the extent of variation between stated and actual WTP values and, (3) explore the reasons for the variation. METHODS: Eight electronic databases were searched, along with citations and reference reviews. 50 papers detailing 159 comparisons were identified and reviewed using a standard proforma. Two reviewers each were involved in the paper selection, review and data extraction. Meta-analysis was conducted using random effects models for ratios of means and percentage differences separately. Meta-bias was investigated using funnel plots. RESULTS: Hypothetical WTP was on average 3.2 times greater than actual WTP, with a range of 0.7-11.8 and 5.7 (0.0-13.6) for ratios of means and percentage differences respectively. However, key methodological differences between surveys of hypothetical and actual values were found. In the meta-analysis, high levels of heterogeneity existed. The overall effect size for mean summaries was 1.79 (1.56-2.04) and 2.37 (1.93-2.80) for percent summaries. Regression analyses identified mixed results on the influence of the different experimental protocols on the variation between stated and actual WTP values. Results indicating publication bias did not account for differences in study design. CONCLUSIONS: The evidence on the criterion validity for CV studies is more mixed than authors are representing because substantial differences in study design between hypothetical and actual WTP/WTA surveys are not accounted for.

## OA: OpenAlex alone for systematic reviews

### OA-N009
**An analysis of the suitability of OpenAlex for bibliometric analyses** (2024) DOI: 10.48550/arxiv.2404.17663
Evidence: OpenAlex get_work, raw/033_OpenAlex_get_work.json

Scopus and the Web of Science have been the foundation for research in the science of science even though these traditional databases systematically underrepresent certain disciplines and world regions. In response, new inclusive databases, notably OpenAlex, have emerged. While many studies have begun using OpenAlex as a data source, few critically assess its limitations. This study, conducted in collaboration with the OpenAlex team, addresses this gap by comparing OpenAlex to Scopus across a number of dimensions. The analysis concludes that OpenAlex is a superset of Scopus and can be a reliable alternative for some analyses, particularly at the country level. Despite this, issues of metadata accuracy and completeness show that additional research is needed to fully comprehend and address OpenAlex's limitations. Doing so will be necessary to confidently use OpenAlex across a wider set of analyses, including those that are not at all possible with more constrained databases.

### OA-N011
**The indexation of retracted literature in seven principal scholarly databases: a coverage comparison of dimensions, OpenAlex, PubMed, Scilit, Scopus, The Lens and Web of Science** (2024) DOI: 10.1007/s11192-024-05034-y
Evidence: Scite search_literature, raw/025_Scite_search_literature.json

AbstractIn this study, the coverage and overlap of retracted publications, retraction notices and withdrawals are compared across seven significant scholarly databases, with the aim to check for discrepancies, pinpoint the causes of those discrepancies, and choose the best product to produce the most accurate picture of retracted literature. Seven scholarly databases were searched to obtain all the retracted publications, retraction notices and withdrawal from 2000. Only web search interfaces were used, excepting in OpenAlex and Scilit. The findings demonstrate that non-selective databases (Dimensions, OpenAlex, Scilit, and The Lens) index a greater amount of retracted literature than do databases that rely their indexation on venue selection (PubMed, Scopus, and WoS). The key factors explaining these discrepancies are the indexation of withdrawals and proceeding articles. Additionally, the high coverage of OpenAlex and Scilit could be explained by the inaccurate labeling of retracted documents in Scopus, Dimensions, and The Lens. 99% of the sample is jointly covered by OpenAlex, Scilit and WoS. The study suggests that research on retracted literature would require querying more than one source and that it should be advisable to accurately identify and label this literature in academic databases.

### OA-N008
**Two Vocabularies, One Phenomenon: Metadata Bias in AI Evidence Synthesis on Fertility Decline** (2026) DOI: 10.48550/arxiv.2607.09409
Evidence: abstract (Sol pool works.json)

Declining fertility is one of the defining policy questions of the next decade, and increasingly, what policymakers know about it is shaped by AI-synthesising the evidence base. But ask such a tool about reproduction and the answer depends on the word you use. The same phenomenon, framed clinically (e.g, infertility, IVF) or socially (e.g., childlessness, fertility intentions), is catalogued with radically different completeness. And the catalogue as much, if not more than the underlying scholarship, is what AI synthesis begins with (Bolaños et al., 2024). That databases under-index the social sciences, books, and grey literature is well established (Visser et al., 2021). What is new here is holding the topic fixed and asking whether metadata gaps act as a hidden policy filter on a single contested issue: the determinants of (in)fertility. We use two OpenAlex queries on the same phenomenon: a clinical basket (infertility, subfertility, ART, IVF, fecundity; n=101,645) and a social basket (childlessness, social infertility, fertility intentions, reproductive decision-making; n=3,646). We compare them on metadata completeness, open access, output type, and institutional provenance. The social framing is consistently less machine-legible: output skewed to books and dissertations, authorship university -- rather than healthcare-based. Open access rates are essentially equal (43.1% vs 41.3%), so the gap is in indexing depth, not paywalls, suggesting simple OA mandates will not fix it. On this same mixed literature, even before any coverage bias enters the picture, LLM tools already miss more than they catch when asked to extract hypotheses and claims (Uprety et al., 2025); the bias documented here compounds an already-imperfect extraction stage.

### OA-N001
**A comparison of preprint search aggregators: comprehensive identification of preprints in the information retrieval stage of evidence syntheses** (2026) DOI: 10.1017/rsm.2026.10101
Evidence: abstract (Sol pool works.json)

Abstract This study investigated information retrieval of preprint records in the context of evidence synthesis work and compared 12 sources used to discover preprints. Identification of grey literature is often required or recommended in evidence synthesis guidance, and preprints ...
OpenAlex had the highest coverage of preprints among the sources we tested.
As of October 31, 2024, it contained 6,398,000 preprint records.
In medRxiv coverage tests, OpenAlex had 94.44% and 92.4% of the total and 2022 coverage compared to the original server counts.
For desirable features, it provides the ability to limit to specific servers and publication dates, proximity searching, and wildcards, but lacks multi-line searches, controlled vocabulary, links to the final publication, and the ability to exclude published preprints.
For this reason, we recommend Europe PMC, Lens.org, and OpenAlex.

### OA-N003
**Cost-effectiveness of Microsoft Academic Graph with machine learning for automated study identification in a living map of coronavirus disease 2019 (COVID-19) research** (2021) DOI: 10.12688/wellcomeopenres.17141.2
Evidence: OpenAlex get_work, raw/045_OpenAlex_get_work.json

Background: Identifying new, eligible studies for integration into living systematic reviews and maps usually relies on conventional Boolean updating searches of multiple databases and manual processing of the updated results. Automated searches of one, comprehensive, continuously updated source, with adjunctive machine learning, could enable more efficient searching, selection and prioritisation workflows for updating (living) reviews and maps, though research is needed to establish this. Microsoft Academic Graph (MAG) is a potentially comprehensive single source which also contains metadata that can be used in machine learning to help efficiently identify eligible studies. This study sought to establish whether: (a) MAG was a sufficiently sensitive single source to maintain our living map of COVID-19 research; and (b) eligible records could be identified with an acceptably high level of specificity. Methods: We conducted an eight-arm cost-effectiveness analysis to assess the costs, recall and precision of semi-automated workflows, incorporating MAG with adjunctive machine learning, for continually updating our living map. Resource use data (time use) were collected from information specialists and other researchers involved in map production. Our systematic review software, EPPI-Reviewer, was adapted to incorporate MAG and associated machine learning workflows, and also used to collect data on recall, precision, and manual screening workload. Results: The semi-automated MAG-enabled workflow dominated conventional workflows in both the base case and sensitivity analyses. At one month our MAG-enabled workflow with machine learning, active learning and fixed screening targets identified 469 additional, eligible articles for inclusion in our living map, and cost £3,179 GBP per week less, compared with conventional methods relying on Boolean searches of Medline and Embase. Conclusions: We were able to increase recall and coverage of a large living map, whilst reducing its production costs. This finding is likely to be transferrable to OpenAlex, MAG's successor database platform.

### OA-N006
**OpenAlex (product review)** (2025) DOI: 10.29173/jchla29885
Evidence: OpenAlex get_work, raw/046_OpenAlex_get_work.json

This review describes the utility of the open bibliographic database OpenAlex. In addition to providing a collaborative overview of the product, the individual authors explore OpenAlex’s use for systematic literature searching/evidence synthesis (ZP) and its value as a source of open linked bibliometric data (JY). Overall, OpenAlex is a promising option for both evidence synthesis searches and bibliometric analyses, but a more systematic test and comparison - against widely used subscription citation indexes and other openly accessible sources such as Lens.org, and Google Scholar - would be beneficial.

### OA-N007
**The OpenAlex database in review: Evaluating its applications, capabilities, and limitations** (2026) DOI: 10.1016/j.joi.2026.101800
Evidence: title only

(none)

### OA-N012
**A Comparison of OpenAlex With Scopus and Web of Science for Tracking Scholarly Nursing Literature** (2025) DOI: 10.1177/23779608251361012
Evidence: Scite search_literature, raw/025_Scite_search_literature.json

Background
            Researchers have traditionally used commercial databases such as Scopus and Web of Science to track scholarly literature and ascertain the impact of publications in terms of citations. In recent years, new open data sources, such as OpenAlex, have appeared, which broaden the array of tools accessible for exploring academic literature.
          
          
            Objective
            This study compares the coverage of scholarly nursing literature by OpenAlex, Scopus, and Web of Science in terms of journals, articles, and citations indexed.
          
          
            Methods
            A list of nursing journals indexed by OpenAlex, Scopus, and Web of Science was compiled to compare the titles covered in terms of country of publication, publisher, and open access availability. Citations of nursing articles published between 2000 and 2022 in the three sources were also analyzed.
          
          
            Results
            OpenAlex indexes nearly all the journals covered by Scopus and Web of Science, plus additional sources from countries outside the Western world. In terms of individual articles, OpenAlex indexes more citations than Scopus and Web of Science.
          
          
            Conclusion
            OpenAlex is a comprehensive source for tracking nursing literature. Currently, its main limitation lies in the lack of a user-friendly web interface, as the need to use an API for data retrieval can complicate the search process for end users.

### OA-N002
**Enhancing the scope of the Trials to Publications tool by identifying ClinicalTrial.gov registry mentions in full-text** (2026) DOI: 10.1186/s13063-026-09747-8
Evidence: abstract (Sol pool works.json)

We have previously described a free, public web-based tool, Trials to Publications, https://arrowsmith.psych.uic.edu/cgi-bin/arrowsmith_uic/TrialPubLinking/trial_pub_link_start.cgi , which employs a machine-learning model based on title, abstract, and other metadata features t...
Thus, OpenAlex would not suffice as a single comprehensive source of information for extracting NCT numbers.
Including the three additional sources (i.e., EuroPMC full-text, Trial Background articles and OpenAlex) increased the number of unique articles to 12,404, which is 66.1% over baseline.
The set of publications identified via querying OpenAlex included some linked results publications arising from PubMed and PubMed Central, as well as from clinical journals that are not indexed in PubMed, e.g., regional and foreign-language journals, including review articles and other diverse types of publications as well (e.g., book chapters) that discuss the trials.
Interestingly, as shown in Additional file 1, despite its wide scope, OpenAlex does not appear to have full coverage of PubMed or PubMed Central article texts, since only 43% and 46% of NCT mentions retrieved from PubMed and EuroPMC, respectively, were also retrieved from queries to OpenAlex.org with full-text search.

### OA-N013
**BibliZap: An exploratory evaluation of an automated multi-level citation searching tool for systematic and rapid reviews** (2026) DOI: 10.1017/rsm.2026.10079
Evidence: Scite search_literature, raw/025_Scite_search_literature.json

Abstract
                  The exponential growth of scientific literature poses increasing challenges for evidence synthesis. Systematic reviews (SRs) usually rely on keyword-based database searches, which are limited by inconsistent terminology and indexing delays. Citation searching—identifying studies that cite or are cited by known relevant articles—offers a complementary route to uncover additional evidence but remains poorly automated and integrated into screening workflows. We developed BibliZap, an open-source, fully automated citation-searching tool built on Lens.org data, performing multi-level forward and backward citation searches with relevance-based ranking. Its performance was evaluated across 66 published SRs, comparing five approaches: (1) PubMed-only searches; (2) PubMed followed by BibliZap restricted to the top 500 ranked results; (3) PubMed followed by full BibliZap screening; and (4–5) two exploratory early-stop strategies where BibliZap was initiated after identifying the first or the first three PubMed relevant records. The primary outcome was sensitivity, with secondary assessments of screening workload and precision. When used after PubMed screening, BibliZap increased mean sensitivity from 75% to 97%, achieving complete recall in over half of the reviews. Screening only the top 500 outputs still allowed over 90% of reviews to reach or exceed 80% recall. BibliZap recovered a median of three additional included articles per review, not retrieved by PubMed, while adding a median of 6,450 additional records. Citation searching via BibliZap enhances the completeness of evidence retrieval in SRs based on restricted database searches and supports transparent, scalable workflows adaptable to rapid and exploratory review contexts.

### OA-N004
**Automated Citation Searching in Systematic Review Production: A Simulation Study Protocol and Framework** (2023) DOI: 10.22541/au.169028985.56828301/v1
Evidence: abstract (Sol pool works.json), truncated

Citation mining, citation searching or snowball searches have been recommended as a supplementary search method in the conduct of systematic searches for evidence retrieval as part of systematic review production. However, manual methods are extremely costly and time-consuming, with limited empirica...

### OA-N005
**An Open Source Web Application for Automated Citation Searching via Semantic Scholar and OpenAlex** (2024) DOI: 10.26180/26785558
Evidence: abstract (Sol pool works.json)

Citation searching involves looking through the reference section of an article (Backward citation) and also all papers that have cited the starting article (Forward citation) as a means to obtain potentially relevant articles for a given research question or evidence synthesis task. This is also known as snowballing. This app aims to facilitate that to a non-technical audience. Under the hood we are querying the Semantic Scholar Application Programming Interface, which holds a database of over 200 million papers, from a range of sources, including PubMed, Preprint servers, and Microsoft Academic Graph. We recently added support for OpenAlex as well which has comparable coverage. This is part of a doctoral project investigating how to incorporate AI and automation into evidence synthesis, and work is underway in empirically investigating best practice in utilising automated citation searching during evidence retrieval.

### OA-N010
**Investigating Document Type, Language, Publication Year, and Author Count Discrepancies Between OpenAlex and Web of Science** (2025) DOI: 10.48550/arxiv.2508.18620
Evidence: OpenAlex get_work, raw/034_OpenAlex_get_work.json

Bibliometrics, whether used for research or research evaluation, relies on large multidisciplinary databases of research outputs and citation indices. The Web of Science (WoS) was the main supporting infrastructure of the field for more than 30 years until several new competitors emerged. OpenAlex, a bibliographic database launched in 2022, has distinguished itself for its openness and extensive coverage. While OpenAlex may reduce or eliminate barriers to accessing bibliometric data, one of the concerns that hinders its broader adoption for research and research evaluation is the quality of its metadata. This study aims to assess metadata quality in OpenAlex and WoS, focusing on document type, publication year, language, and number of authors. By addressing discrepancies and misattributions in metadata, this research seeks to enhance awareness of data quality issues that could impact bibliometric research and evaluation outcomes.
