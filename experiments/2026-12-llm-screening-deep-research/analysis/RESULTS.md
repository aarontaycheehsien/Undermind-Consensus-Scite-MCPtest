# Results

Pool: 164 works after deduplication: 154 at grade 2 (meet the inclusion criterion), 10 at grade 1, 0 at grade 0. Judgements are provisional LLM judgements (see judgements/README.md).

Strict measures count grade 2 only. P = precision; R = relative recall against the pool's 154 grade-2 works (the union of two runs, not all relevant literature); nDCG uses gains 3/1/0. Positions past the end of a list count as non-relevant, which penalises short lists.

## Both runs at each cut-off

| Run | List length | k | P@k | R@k | nDCG@k | Grade-2 works in top k | Lenient P@k |
|---|---|---|---|---|---|---|---|
| D1 | 173 | 10 | 1.00 | 0.06 | 1.000 | 10 | 1.00 |
| D1 | 173 | 20 | 1.00 | 0.13 | 1.000 | 20 | 1.00 |
| D1 | 173 | 30 | 1.00 | 0.19 | 1.000 | 30 | 1.00 |
| D1 | 173 | 40 | 1.00 | 0.26 | 1.000 | 40 | 1.00 |
| D1 | 173 | 50 | 1.00 | 0.32 | 1.000 | 50 | 1.00 |
| D1 | 173 | 173 | 0.87 | 0.98 | 0.984 | 151 | 0.93 |
| D2 | 30 | 10 | 1.00 | 0.06 | 1.000 | 10 | 1.00 |
| D2 | 30 | 20 | 1.00 | 0.13 | 1.000 | 20 | 1.00 |
| D2 | 30 | 30 | 1.00 | 0.19 | 1.000 | 30 | 1.00 |
| D2 | 30 | 40 | 0.75 | 0.19 | 0.826 | 30 | 0.75 |
| D2 | 30 | 50 | 0.60 | 0.19 | 0.710 | 30 | 0.60 |

## Grade composition of each full list

| Run | Works | Grade 2 | Grade 1 | Grade 0 | Duplicate positions |
|---|---|---|---|---|---|
| D1 | 161 | 151 | 10 | 0 | 12 |
| D2 | 30 | 30 | 0 | 0 | 0 |

## Overlap

- All works: 27 shared of 164 (Jaccard 0.16).
- Grade-2 works: 27 found by both, 124 by D1 only, 3 by D2 only (Jaccard 0.18).

### Grade-2 works found only by D1 (124)

- rank 3: W003 Evaluating large language models for title/abstract screening: a systematic review and meta-analysis & development of new tool (2023)
- rank 5: W005 Evaluating Large Language Models for Literature Screening: A Systematic Review of Sensitivity and Workload Reduction (2025)
- rank 10: W010 Automated Paper Screening for Clinical Reviews Using Large Language Models: Data Analysis Study (2023)
- rank 11: W011 Title and abstract screening for literature reviews using large language models: an exploratory study in the biomedical domain (2024)
- rank 12: W012 Development and evaluation of prompts for a large language model to screen titles and abstracts in a living systematic review (2025)
- rank 17: W017 The Use of Generative Artificial Intelligence in Systematic Literature Reviews: A Rapid Review of the Literature. (2026)
- rank 19: W019 A biomedical BERT ensemble (TITAN-SR) outperformed active learning and LLM chatbots for systematic-review title and abstract screening: development and external validation. (2026)
- rank 21: W021 Testing the utility of GPT for title and abstract screening in environmental systematic evidence synthesis (2025)
- rank 22: W022 Generative pretrained transformer models can function as highly reliable second screeners of titles and abstracts in systematic reviews: A proof of concept and common guidelines. (2025)
- rank 23: W023 Artificial intelligence-driven study selection in systematic reviews of randomized controlled trials, emulated trials and economic evaluation studies using large language models (2026)
- rank 24: W024 Human-Comparable Sensitivity of Large Language Models in Identifying Eligible Studies Through Title and Abstract Screening: 3-Layer Strategy Using GPT-3.5 and GPT-4 for Systematic Reviews (2024)
- rank 25: W025 Collaborative large language models (LLMs) are all you need for screening in systematic reviews (2026)
- rank 28: W028 Large language models for conducting systematic reviews: on the rise, but not yet ready for use - a scoping review (2024)
- rank 29: W029 Validating Loon Lens 1.0 for Autonomous Abstract Screening and Confidence-Guided Human-in-the-Loop Workflows in Systematic Reviews. (2025)
- rank 31: W031 Prompt engineering of large language models for paper screening in medical meta-analyses and systematic reviews: A prospective comparative study (2026)
- rank 32: W032 Artificial Intelligence Tools for Automating Evidence Synthesis: Scoping Review (2025)
- rank 34: W034 Automated literature screening using large language models in headache research: a comparative performance evaluation of seven models using zero-shot and iterative prompt refinement (2026)
- rank 35: W035 Large language model-based multiagent collaboration for abstract screening toward automated systematic reviews (2026)
- rank 36: W036 Role of Generative Artificial Intelligence in Assisting Systematic Review Process in Health Research: A Systematic Review. (2025)
- rank 38: W038 Accelerating the pace and accuracy of systematic reviews using AI: a validation study (2024)
- rank 40: W040 Using full agreement across multiple large language models for title-and-abstract screening in systematic reviews: a proof-of-concept (2026)
- rank 41: W041 Capability of ChatGPT to support the screening process of scoping reviews: A feasibility study (2024)
- rank 42: W042 Evaluating human and LLM screening workflows in a conceptually complex scoping review: Recall-workload trade-offs and run-to-run consistency (2026)
- rank 45: W045 Comparing supervised machine learning and large language models in title-abstract screening (2026)
- rank 46: W046 Optimal large language models to screen citations for systematic reviews (2025)
- rank 47: W047 Screening Automation for Systematic Reviews: A 5-Tier Prompting Approach Meeting Cochrane’s Sensitivity Requirement (2024)
- rank 48: W048 Evaluating a Locally Deployed 20-Billion Parameter Large Language Model for Automated Abstract Screening in Systematic Reviews (2026)
- rank 49: W049 Streamlining systematic reviews with large language models using prompt engineering and retrieval augmented generation (2024)
- rank 50: W050 LLM-Based Classifiers Can Reduce the Proportion of Records to Screen with Minimal Loss of Relevant Studies: A Case Study. (2026)
- rank 51: W051 SciLitBench: Benchmark and Design Principles for LLM-Powered Systematic Literature Reviews (2026)
- rank 52: W052 Impact of prompt engineering and workflow modifications on the performance of a Delphi-based automated abstract screening system in a psychiatric systematic review (2026)
- rank 53: W053 Machine Learning Tools To (Semi-)Automate Evidence Synthesis: A Rapid Review and Evidence Map (2025)
- rank 55: W055 Leveraging LLMs for Title and Abstract Screening for Systematic Review: A Cost-effective Dynamic Few-shot Learning Approach (2025)
- rank 56: W056 A question-answering framework for automated abstract screening using large language models (2024)
- rank 57: W057 Operationalising LLM-assisted screening of literature to support systematic reviews (2026)
- rank 58: W058 Is Large Language Model-Assisted Citation Screening Feasible in a Scoping Review on Nonpharmacological Interventions for Delirium in Patients With Cancer? (2025)
- rank 59: W059 Development of meta-prompts for Large Language Models to screen titles and abstracts for diagnostic test accuracy reviews (2023)
- rank 60: W060 Systematically evaluating LLM-based title-abstract screening configurations: toward a workflow for systematic reviews (2026)
- rank 61: W061 Large language models for literature screening in conceptually complex and interdisciplinary reviews (2026)
- rank 62: W062 Evaluating Large Language Models for Radiology Systematic Review Title and Abstract Screening. (2025)
- rank 63: W063 LitAutoScreener: Development and Validation of an Automated Literature Screening Tool in Evidence-Based Medicine Driven by Large Language Models (2025)
- rank 64: W064 Enhancing AI for citation screening in literature reviews: Improving accuracy with ensemble models (2025)
- rank 65: W065 Dual-Model LLM Ensemble via Web Chat Interfaces Reaches Near-Perfect Sensitivity for Systematic-Review Screening: A Multi-Domain Validation with Equivalence to API Access (2025)
- rank 66: W066 A prompt-based tutorial for large language model–assisted screening in systematic reviews and meta-analyses (2026)
- rank 68: W068 ChatGPT (GPT-3.5) versus human reviewers for title-and-abstract screening in a scoping review: A retrospective comparative evaluation (2026)
- rank 71: W070 Collaborating with large language models in literature screening for a systematic review of college students’ GenAI literacy (2026)
- rank 72: W071 Validation of automated paper screening for esophagectomy systematic review using large language models (2025)
- rank 73: W072 Automating Screening of Titles and Abstracts in Systematic Reviews: An Assessment of GPT-4o mini (2026)
- rank 74: W073 Automated Literature Screening for Hepatocellular Carcinoma Treatment Through Integration of 3 Large Language Models: Methodological Study (2025)
- rank 75: W074 LLM-Assisted Abstract Screening with OLIVER: Evaluating Calibration and Single-Model vs. Actor-Critic Configurations in Literature Reviews (2025)
- rank 76: W075 Artificial Intelligence Resources for the Screening of Titles and Abstracts in Systematic Reviews: A Scoping Review (2026)
- rank 77: W076 Weakly Supervised Active Learning for Abstract Screening Leveraging LLM-Based Pseudo-Labeling (2025)
- rank 78: W077 Qualitative Analysis of Discrepancy Patterns Between Large Language Models and Human Reviewers in Abstract Screening for Systematic Reviews. (2026)
- rank 79: W078 Enhancing systematic literature reviews with generative artificial intelligence: development, applications, and performance evaluation (2025)
- rank 80: W079 Linguistic Polarity and Decision Architecture in LLM-Based Abstract Screening for Systematic Reviews (2026)
- rank 81: W080 Understanding LLMs in Title-Abstract Screening: From Disagreements to Recommendations (2026)
- rank 82: W081 A comparative study of screening performance between abstrackr and GPT models: Systematic review and contextual analysis (2025)
- rank 83: W082 Exploratory Evaluation of Large Language Models for Reducing Language Bias in Systematic Review Screening (2026)
- rank 84: W083 Validating Large Language Models for Title-Abstract Screening in Low-Prevalence Systematic Reviews: An Environmental Science Case Study (2026)
- rank 86: W085 Supporting Literature Reviews: A Comparison Between Human and Generative Artificial Intelligence Screening for a Scoping Review. (2026)
- rank 89: W088 AI-assisted evidence screening method for systematic reviews in environmental research: integrating ChatGPT with domain knowledge (2025)
- rank 90: W089 Large language models for the Screening Step in Systematic Reviews in Dentistry. (2025)
- rank 91: W090 JARVIS, should this study be selected for full-text screening? Performance of a Joint AI-ReViewer Interactive Screening tool for systematic reviews (2026)
- rank 92: W091 Bio-SIEVE: Exploring Instruction Tuning Large Language Models for Systematic Review Automation (2023)
- rank 93: W092 Can large language models fully automate or partially assist paper selection in systematic reviews? (2025)
- rank 94: W093 Fine-Tuning A Large Language Model for Systematic Review Screening (2026)
- rank 95: W094 Evaluating GPT Models for Automated Literature Screening in Wastewater-Based Epidemiology (2024)
- rank 96: W095 Performance of large language models on screening titles and abstracts of urology-related systematic reviews (2026)
- rank 97: W096 Accelerating clinical evidence synthesis with large language models (2024)
- rank 98: W097 Implementation and evaluation of an additional GPT-4-based reviewer in PRISMA-based medical systematic literature reviews (2024)
- rank 99: W098 Can machine learning help accelerate article screening for systematic reviews? Yes, when article separability in embedding space is high (2025)
- rank 100: W099 Leveraging open-source large language models (LLMs) in scoping reviews: a case study on disability and AI applications (2025)
- rank 101: W100 Accuracy of GPT-3.5-turbo in automated screening of systematic reviews on thermography in health (2026)
- rank 103: W102 The AI Reviewer: Evaluating AI’s Role in Citation Screening for Streamlined Systematic Reviews (2025)
- rank 104: W103 Validation of Synthesa AI, a Large Language Model-Based Screening Tool for Systematic Reviews: Results from Nine Pharmacologic Studies. (2025)
- rank 106: W105 Title and abstract screening for systematic reviews with Jev, a System One model: comparison with generative large language models (2026)
- rank 107: W106 Deploying Local Large Language Models for Automated Article Screening in Scientific Literature Reviews (2026)
- rank 108: W107 Large Language Models for Title/Abstract Screening in Systematic Literature Reviews: A Case Study in Precision Livestock Farming (2025)
- rank 109: W108 Benchmarking a Local Schema-Constrained Large Language Model Pipeline for Abstract Screening and Evidence Mapping (2026)
- rank 110: W109 Evaluating the Efficacy of Large Language Models for Systematic Review and Meta-Analysis Screening (2024)
- rank 111: W110 Evaluating prompting strategies and large language models in systematic literature review screening: Relevance and task-stage classification. (2026)
- rank 112: W111 AI-Assisted Systematic Review: Humans Still Need to Review All Abstracts for Inclusion (2025)
- rank 113: W112 Cutting Through the Clutter: The Potential of LLMs for Efficient Filtration in Systematic Literature Reviews (2024)
- rank 115: W114 Assessing Probability Rating Performance for Large Language Models in Systematic Literature Review Automation (2026)
- rank 116: W115 Large language models for systematic reviews were reported to perform well but rarely with verifiable safeguards: a cross-sectional study. (2026)
- rank 117: W116 Automating Abstract Screening in Research Synthesis Using Large Language Models: A Tutorial and Proof-of-Concept Study (2026)
- rank 118: W117 GPT-3.5 Turbo and GPT-4 Turbo in Title and Abstract Screening for Systematic Reviews (2025)
- rank 119: W118 Large Language Model-Assisted Systematic Review: Validation Based on Cochrane Review Data (2025)
- rank 120: W119 Stage-Aware Governance of Large Language Models: Managing Uncertainty and Human Oversight in AI-Assisted Literature Review Systems (2026)
- rank 121: W120 The emergence of large language models as tools in literature reviews: a large language model-assisted systematic review (2024)
- rank 122: W121 Performance and Consistency of Large Language Models in Key Labor-Intensive Tasks of Systematic Reviews. (2026)
- rank 123: W122 Evaluating and explaining LLM classification for automatic screening in Systematic Reviews (2026)
- rank 124: W123 A Hybrid Delphi-Inspired Expert-LLM Workflow for Efficient Evidence Screening in Systematic Reviews (2026)
- rank 125: W124 Can AI be a Scholar? A Systematic Review on the Role of Generative AI in Systematic Literature Reviews (2025)
- rank 126: W125 Class Imbalance and Batch Effects in LLM-Based Screening for Systematic Reviews (2026)
- rank 127: W126 Accelerating Disease Model Parameter Extraction: An LLM-Based Ranking Approach to Select Initial Studies For Literature Review Automation (2025)
- rank 128: W127 Efficiency of LLM-Based Systematic Review Screening: Mimicking Human Expert Cognition (2025)
- rank 129: W128 Exploring the Capabilities of Generative AI in Supporting Diagnostic Test Accuracy Reviews (2026)
- rank 130: W129 Performance of LLMs in Citation Screening: A Comparison Across Datasets with Varied Inclusion Rates (2025)
- rank 131: W130 GPT-4o Assists Systematic Review Screening with High Precision (2025)
- rank 132: W131 Lightweight open-source reasoning large language model for evidence synthesis screening (2026)
- rank 133: W132 AISysRev - LLM-based Tool for Title-abstract Screening (2025)
- rank 134: W133 Large language models streamline automated systematic review: A preliminary study (2025)
- rank 135: W134 Leveraging ChatGPT for systematic reviews: how accurate is it for screening by title and abstract? (2024)
- rank 136: W135 Accelerating literature screening for systematic literature reviews with Large Language Models - development, application, and first evaluation of a solution (2023)
- rank 137: W136 Large Language Models-aided Literature Reviews: A Study on Few-Shot Relevance Classification (2024)
- rank 138: W137 Systematic Literature Reviews With Two Multi-Agentic Systems And Human-In-The-Loop (2026)
- rank 140: W139 Evaluating DeepSeek for Automated Screening of Chinese Educational Literature: A Reliability-Centered Study of a Domestic LLM in a High-Ambiguity Domain (2025)
- rank 141: W140 Enhancing Evidence Synthesis Efficiency: Leveraging Large Language Models and Agentic Workflows for Optimized Literature Screening (2025)
- rank 142: W141 A human-LLM collaborative annotation approach for screening articles on precision oncology randomized controlled trials (2025)
- rank 145: W144 LLM4SCREENLIT: Recommendations on Assessing the Performance of Large Language Models for Screening Literature in Systematic Reviews (2025)
- rank 146: W145 Large Language Models as Tools for Clinical Guideline Development (2025)
- rank 147: W146 Performance Comparison of Large Language Models for Efficient Literature Screening (2025)
- rank 149: W148 How Well Do ChatGPT and Claude Perform in Study Selection for Systematic Review in Obstetrics (2025)
- rank 150: W149 Evaluating the Efficacy and Efficiency of GPT-5 for Automated Title and Abstract Screening in Orthopedic Surgery Systematic Reviews (2025)
- rank 155: W153 MSR44 How Accurate Are Large Language Models for Abstract Screening in Systematic Literature Reviews? (2024)
- rank 156: W154 Comparative Performance of Five Large Language Models in Systematic Review Abstract Screening (2026)
- rank 157: W155 Combining large language models enhances screening sensitivity in systematic reviews. (2025)
- rank 162: W156 A Large Language Model-Driven Strategy for High-Precision Abstract Screening in Systematic Reviews (2026)
- rank 163: W157 Improving Literature Screening Efficiency with Large Language Model-Assisted Abstract Triage (2026)
- rank 164: W158 Designing GTP3 prompts to screen articles for systematic reviews of RCTs (2024)
- rank 169: W159 Can Large Language Models Automate Systematic Studies of Literature? Exploring Automated Screening - A Case Study in the Field of Computer Science Education (None)
- rank 171: W160 SA16 Automating Systematic Literature Review Abstract Screening Using Large Language AI Models: A Development and Validation Study (2024)
- rank 173: W161 MSR59 Evaluating Systematic Literature Review Screening Performance of Seven Large Language Models in Response to Different Prompting Strategies (2024)

### Grade-2 works found only by D2 (3)

- rank 10: W162 Audited large language model triage for systematic review screening in national clinical guideline production: validation and prospective deployment (2026)
- rank 20: W163 The Promise and Challenges of Using LLMs to Accelerate the Screening Process of Systematic Reviews (2024)
- rank 29: W164 Screening articles for systematic reviews with ChatGPT (None)

## Exploratory (post hoc, not in the protocol): reviews and primary studies

Grade-2 works split into evidence syntheses (rule S5 or S10: systematic, scoping, rapid or meta-epidemiological reviews and meta-analyses) and primary empirical studies.

| Run | Reviews found | Primary studies found |
|---|---|---|
| D1 | 15 of 15 | 136 of 139 |
| D2 | 3 of 15 | 27 of 139 |

D2's 30 works against D1's top 30: 16 in common. Ranks in D1 of the works both runs found: 1, 2, 4, 6, 7, 8, 9, 13, 14, 15, 16, 18, 20, 26, 27, 30, 33, 37, 39, 43, 44, 54, 67, 70, 85, 87, 105.

## Sensitivity (fixed in the protocol)

**S1. Multi-stage studies regraded 1** (a 'primary focus' reading, like the earlier experiment's rule R1): 16 works carry rule S1; grade-2 works fall from 154 to 139.

| Run | k | P@k | R@k | nDCG@k | P@k (S1) | R@k (S1) | nDCG@k (S1) |
|---|---|---|---|---|---|---|---|
| D1 | 20 | 1.00 | 0.13 | 1.000 | 0.95 | 0.14 | 0.978 |
| D1 | 50 | 1.00 | 0.32 | 1.000 | 0.94 | 0.34 | 0.968 |
| D1 | 173 | 0.87 | 0.98 | 0.984 | 0.79 | 0.98 | 0.975 |
| D2 | 20 | 1.00 | 0.13 | 1.000 | 0.90 | 0.13 | 0.945 |
| D2 | 30 | 1.00 | 0.19 | 1.000 | 0.90 | 0.19 | 0.942 |
| D2 | 50 | 0.60 | 0.19 | 0.710 | 0.54 | 0.19 | 0.669 |

**S2.** Undermind's written summary has no ranked list, so S2 could not be computed.
