# Results

Pool: 162 works after deduplication: 135 at grade 2 (meet the inclusion criterion), 27 at grade 1, 0 at grade 0. Judgements are provisional LLM judgements (see judgements/README.md).

Strict measures count grade 2 only. P = precision; R = relative recall against the pool's 135 grade-2 works (the union of two runs, not all relevant literature); nDCG uses gains 3/1/0. Positions past the end of a list count as non-relevant, which penalises short lists.

## Both runs at each cut-off

| Run | List length | k | P@k | R@k | nDCG@k | Grade-2 works in top k | Lenient P@k |
|---|---|---|---|---|---|---|---|
| D1 | 172 | 10 | 0.90 | 0.07 | 0.954 | 9 | 1.00 |
| D1 | 172 | 20 | 0.95 | 0.14 | 0.970 | 19 | 1.00 |
| D1 | 172 | 30 | 0.93 | 0.21 | 0.962 | 28 | 1.00 |
| D1 | 172 | 40 | 0.95 | 0.28 | 0.969 | 38 | 1.00 |
| D1 | 172 | 50 | 0.90 | 0.33 | 0.945 | 45 | 1.00 |
| D1 | 172 | 172 | 0.78 | 0.99 | 0.983 | 134 | 0.93 |
| D2 | 40 | 10 | 0.90 | 0.07 | 0.951 | 9 | 1.00 |
| D2 | 40 | 20 | 0.85 | 0.13 | 0.925 | 17 | 1.00 |
| D2 | 40 | 30 | 0.87 | 0.19 | 0.927 | 26 | 1.00 |
| D2 | 40 | 40 | 0.88 | 0.26 | 0.928 | 35 | 1.00 |
| D2 | 40 | 50 | 0.70 | 0.26 | 0.798 | 35 | 0.80 |

## Grade composition of each full list

| Run | Works | Grade 2 | Grade 1 | Grade 0 | Duplicate positions |
|---|---|---|---|---|---|
| D1 | 160 | 134 | 26 | 0 | 12 |
| D2 | 40 | 35 | 5 | 0 | 0 |

## Overlap

- All works: 38 shared of 162 (Jaccard 0.23).
- Grade-2 works: 34 found by both, 100 by D1 only, 1 by D2 only (Jaccard 0.25).

### Grade-2 works found only by D1 (100)

- rank 6: W006 Evaluating Large Language Models for Literature Screening: A Systematic Review of Sensitivity and Workload Reduction (2025)
- rank 7: W007 Automated Paper Screening for Clinical Reviews Using Large Language Models: Data Analysis Study (2023)
- rank 10: W010 MechaScreener: Large Language Model-Based Automated Screening for Systematic Reviews and Research (2026)
- rank 11: W011 Development and evaluation of prompts for a large language model to screen titles and abstracts in a living systematic review (2025)
- rank 14: W014 Making Broad Evidence Synthesis Feasible: An LLM Screening Agent for Meta-Analyses Applied To Suicide Prevention (2026)
- rank 17: W017 Methodological insights into ChatGPT’s screening performance in systematic reviews (2024)
- rank 21: W021 Generative pretrained transformer models can function as highly reliable second screeners of titles and abstracts in systematic reviews: A proof of concept and common guidelines. (2025)
- rank 24: W024 Performance of a Large Language Model in Screening Citations (2024)
- rank 28: W028 Testing the utility of GPT for title and abstract screening in environmental systematic evidence synthesis (2025)
- rank 31: W031 Automated literature screening using large language models in headache research: a comparative performance evaluation of seven models using zero-shot and iterative prompt refinement (2026)
- rank 33: W033 Overcoming High Volume and Complexity: Developing a Large Language Model-Assisted Scoping Review Method for Identifying Long-term Caesarean Section Outcomes. (2026)
- rank 34: W034 A comparative study of screening performance between abstrackr and GPT models: Systematic review and contextual analysis (2025)
- rank 35: W035 Collaborative large language models (LLMs) are all you need for screening in systematic reviews (2026)
- rank 36: W036 Capability of chatbots powered by large language models to support the screening process of scoping reviews: a feasibility study (2026)
- rank 37: W037 Artificial intelligence-driven study selection in systematic reviews of randomized controlled trials, emulated trials and economic evaluation studies using large language models (2026)
- rank 38: W038 A question-answering framework for automated abstract screening using large language models (2024)
- rank 39: W039 Prompt engineering of large language models for paper screening in medical meta-analyses and systematic reviews: A prospective comparative study (2026)
- rank 40: W040 Automated Literature Screening for Hepatocellular Carcinoma Treatment Through Integration of 3 Large Language Models: Methodological Study (2025)
- rank 43: W043 Systematically evaluating LLM-based title-abstract screening configurations: toward a workflow for systematic reviews (2026)
- rank 45: W045 Large language model-based multiagent collaboration for abstract screening toward automated systematic reviews (2026)
- rank 47: W047 How many large language models does title-abstract screening need? Theory, two replications and an evaluation at real prevalence (2026)
- rank 49: W049 Validation of automated paper screening for esophagectomy systematic review using large language models (2025)
- rank 52: W052 Enhancing AI for citation screening in literature reviews: Improving accuracy with ensemble models (2025)
- rank 53: W053 LLM-Based Classifiers Can Reduce the Proportion of Records to Screen with Minimal Loss of Relevant Studies: A Case Study. (2026)
- rank 55: W055 ChatGPT (GPT-3.5) versus human reviewers for title-and-abstract screening in a scoping review: A retrospective comparative evaluation (2026)
- rank 57: W057 Leveraging LLMs for Title and Abstract Screening for Systematic Review: A Cost-effective Dynamic Few-shot Learning Approach (2025)
- rank 58: W058 Enhancing systematic literature reviews with generative artificial intelligence: development, applications, and performance evaluation (2025)
- rank 59: W059 Development of meta-prompts for Large Language Models to screen titles and abstracts for diagnostic test accuracy reviews (2023)
- rank 60: W060 Evaluating a Locally Deployed 20-Billion Parameter Large Language Model for Automated Abstract Screening in Systematic Reviews (2026)
- rank 62: W062 Is Large Language Model-Assisted Citation Screening Feasible in a Scoping Review on Nonpharmacological Interventions for Delirium in Patients With Cancer? (2025)
- rank 63: W063 Harnessing ChatGPT for abstract screening in health-related scoping reviews: the role of structured eligibility criteria (2025)
- rank 64: W064 Dual-Model LLM Ensemble via Web Chat Interfaces Reaches Near-Perfect Sensitivity for Systematic-Review Screening: A Multi-Domain Validation with Equivalence to API Access (2025)
- rank 65: W065 Weakly Supervised Active Learning for Abstract Screening Leveraging LLM-Based Pseudo-Labeling (2025)
- rank 67: W067 Artificial Intelligence Tools for Automating Evidence Synthesis: Scoping Review (2025)
- rank 68: W068 Impact of prompt engineering and workflow modifications on the performance of a Delphi-based automated abstract screening system in a psychiatric systematic review (2026)
- rank 71: W071 SciLitBench: Benchmark and Design Principles for LLM-Powered Systematic Literature Reviews (2026)
- rank 72: W072 Validation of Synthesa AI, a Large Language Model-Based Screening Tool for Systematic Reviews: Results from Nine Pharmacologic Studies. (2025)
- rank 73: W073 TiAb Review Plugin: A Browser-Based Tool for AI-Assisted Study Selection in Systematic Reviews (2026)
- rank 74: W074 Linguistic Polarity and Decision Architecture in LLM-Based Abstract Screening for Systematic Reviews (2026)
- rank 75: W075 Artificial intelligence tools for evidence synthesis in the biomedical field: A living rapid review and evidence map. (2026)
- rank 76: W076 Automating Screening of Titles and Abstracts in Systematic Reviews: An Assessment of GPT-4o mini (2026)
- rank 77: W077 LitAutoScreener: Development and Validation of an Automated Literature Screening Tool in Evidence-Based Medicine Driven by Large Language Models (2025)
- rank 78: W078 Using full agreement across multiple large language models for title-and-abstract screening in systematic reviews: a proof-of-concept (2026)
- rank 79: W079 Large language models for the Screening Step in Systematic Reviews in Dentistry. (2025)
- rank 80: W080 A prompt-based tutorial for large language model–assisted screening in systematic reviews and meta-analyses (2026)
- rank 81: W081 Evaluating Large Language Models for Radiology Systematic Review Title and Abstract Screening. (2025)
- rank 82: W082 LGAR: Zero-Shot LLM-Guided Neural Ranking for Abstract Screening in Systematic Literature Reviews (2025)
- rank 83: W083 Leveraging open-source large language models (LLMs) in scoping reviews: a case study on disability and AI applications (2025)
- rank 84: W084 Collaborating with large language models in literature screening for a systematic review of college students’ GenAI literacy (2026)
- rank 85: W085 Benchmarking a Local Schema-Constrained Large Language Model Pipeline for Abstract Screening and Evidence Mapping (2026)
- rank 86: W086 Automated title and abstract screening for scoping reviews using the GPT-4 Large Language Model (2023)
- rank 87: W087 LLM-Assisted Abstract Screening with OLIVER: Evaluating Calibration and Single-Model vs. Actor-Critic Configurations in Literature Reviews (2025)
- rank 88: W088 Implementation and evaluation of an additional GPT-4-based reviewer in PRISMA-based medical systematic literature reviews (2024)
- rank 89: W089 Title and abstract screening for systematic reviews with Jev, a System One model: comparison with generative large language models (2026)
- rank 90: W090 Harnessing artificial intelligence for efficient systematic reviews: A case study in ecosystem condition indicators (2024)
- rank 92: W092 Qualitative Analysis of Discrepancy Patterns Between Large Language Models and Human Reviewers in Abstract Screening for Systematic Reviews. (2026)
- rank 93: W093 JARVIS, should this study be selected for full-text screening? Performance of a Joint AI-ReViewer Interactive Screening tool for systematic reviews (2026)
- rank 94: W094 Lightweight open-source reasoning large language model for evidence synthesis screening (2026)
- rank 96: W096 Large Language Models for Title/Abstract Screening in Systematic Literature Reviews: A Case Study in Precision Livestock Farming (2025)
- rank 98: W098 A large language model-assisted workflow for generating a living evidence base for climate-sensitive foodborne disease (2026)
- rank 99: W099 Can machine learning help accelerate article screening for systematic reviews? Yes, when article separability in embedding space is high (2025)
- rank 100: W100 Performance of large language models on screening titles and abstracts of urology-related systematic reviews (2026)
- rank 101: W101 Zero-Shot Per-Criteria Prompting for Systematic Review Acceleration: A Case Study of Title and Abstract Filtering Process (2026)
- rank 102: W102 Evaluating GPT Models for Automated Literature Screening in Wastewater-Based Epidemiology (2024)
- rank 103: W103 Performance and Consistency of Large Language Models in Key Labor-Intensive Tasks of Systematic Reviews. (2026)
- rank 104: W104 Assessing the Ability of ChatGPT to Screen Articles for Systematic Reviews (2023)
- rank 105: W105 Auxiliary uncertainty signals for LLM-assisted systematic review screening: a benchmark across eight Cohen drug-class reviews (2026)
- rank 106: W106 Accelerating Disease Model Parameter Extraction: An LLM-Based Ranking Approach to Select Initial Studies For Literature Review Automation (2025)
- rank 107: W107 Automating Abstract Screening in Research Synthesis Using Large Language Models: A Tutorial and Proof-of-Concept Study (2026)
- rank 108: W108 Using GPT‐4 for Title and Abstract Screening in a Literature Review of Public Policies: A Feasibility Study (2025)
- rank 110: W110 Fine-Tuning A Large Language Model for Systematic Review Screening (2026)
- rank 111: W111 Large language models for literature screening in conceptually complex and interdisciplinary reviews (2026)
- rank 112: W112 Exploring the Capabilities of Generative AI in Supporting Diagnostic Test Accuracy Reviews (2026)
- rank 113: W113 AI-assisted evidence screening method for systematic reviews in environmental research: integrating ChatGPT with domain knowledge (2025)
- rank 114: W114 Exploratory Evaluation of Large Language Models for Reducing Language Bias in Systematic Review Screening (2026)
- rank 115: W115 Large Language Model-Assisted Systematic Review: Validation Based on Cochrane Review Data (2025)
- rank 118: W118 REFLECTIVE-TIAB: cost-effective prompt optimization for large language model-based title and abstract screening in literature reviews (2026)
- rank 119: W119 Stage-Aware Governance of Large Language Models: Managing Uncertainty and Human Oversight in AI-Assisted Literature Review Systems (2026)
- rank 120: W120 Deploying Local Large Language Models for Automated Article Screening in Scientific Literature Reviews (2026)
- rank 121: W121 Evaluating and explaining LLM classification for automatic screening in Systematic Reviews (2026)
- rank 122: W122 The Promise and Challenges of Using LLMs to Accelerate the Screening Process of Systematic Reviews (2024)
- rank 123: W123 AI-Assisted Systematic Review: Humans Still Need to Review All Abstracts for Inclusion (2025)
- rank 124: W124 Efficiency of LLM-Based Systematic Review Screening: Mimicking Human Expert Cognition (2025)
- rank 127: W127 Class Imbalance and Batch Effects in LLM-Based Screening for Systematic Reviews (2026)
- rank 128: W128 Assessing Probability Rating Performance for Large Language Models in Systematic Literature Review Automation (2026)
- rank 129: W129 The AI Reviewer: Evaluating AI’s Role in Citation Screening for Streamlined Systematic Reviews (2025)
- rank 130: W130 Evaluating the Efficacy of Large Language Models for Systematic Review and Meta-Analysis Screening (2024)
- rank 131: W131 Synapse: Automated Generation of Systematic Review Protocols and AI-Assisted Screening with Large Language Models (2026)
- rank 133: W133 Can generative AI reliably synthesise literature? exploring hallucination issues in ChatGPT (2025)
- rank 134: W134 Large language models streamline automated systematic review: A preliminary study (2025)
- rank 135: W135 GPT-4o Assists Systematic Review Screening with High Precision (2025)
- rank 136: W136 Leveraging ChatGPT for systematic reviews: how accurate is it for screening by title and abstract? (2024)
- rank 141: W141 A human-LLM collaborative annotation approach for screening articles on precision oncology randomized controlled trials (2025)
- rank 142: W142 Performance of LLMs in Citation Screening: A Comparison Across Datasets with Varied Inclusion Rates (2025)
- rank 146: W146 Evaluating the Efficacy and Efficiency of GPT-5 for Automated Title and Abstract Screening in Orthopedic Surgery Systematic Reviews (2025)
- rank 147: W147 Generative Artificial Intelligence for Systematic Literature Reviews: A Good Practices Report of an ISPOR Special Task Force. (2026)
- rank 149: W148 Comparative Performance of Five Large Language Models in Systematic Review Abstract Screening (2026)
- rank 154: W153 Machine Learning Tools To (Semi-)Automate Evidence Synthesis: A Rapid Review and Evidence Map (2025)
- rank 156: W155 SA16 Automating Systematic Literature Review Abstract Screening Using Large Language AI Models: A Development and Validation Study (2024)
- rank 159: W156 Performance Comparison of Large Language Models for Efficient Literature Screening (2025)

### Grade-2 works found only by D2 (1)

- rank 25: W161 Screening articles for systematic reviews with ChatGPT (2024)

## Exploratory (post hoc, not in the protocol): reviews and primary studies

Grade-2 works split into evidence syntheses (rule S5 or S10: systematic, scoping, rapid or meta-epidemiological reviews and meta-analyses) and primary empirical studies.

| Run | Reviews found | Primary studies found |
|---|---|---|
| D1 | 11 of 11 | 123 of 124 |
| D2 | 4 of 11 | 31 of 124 |

D2's 40 works against D1's top 40: 21 in common. Ranks in D1 of the works both runs found: 1, 2, 3, 4, 5, 8, 9, 12, 13, 15, 16, 18, 19, 20, 22, 23, 25, 26, 29, 30, 32, 41, 42, 44, 46, 50, 51, 54, 56, 61, 66, 69, 70, 91, 95, 97, 116, 125.

## Sensitivity (fixed in the protocol)

**S1. Multi-stage studies regraded 1** (a 'primary focus' reading, like the earlier experiment's rule R1): 26 works carry rule S1; grade-2 works fall from 135 to 112.

| Run | k | P@k | R@k | nDCG@k | P@k (S1) | R@k (S1) | nDCG@k (S1) |
|---|---|---|---|---|---|---|---|
| D1 | 20 | 0.95 | 0.14 | 0.970 | 0.85 | 0.15 | 0.853 |
| D1 | 50 | 0.90 | 0.33 | 0.945 | 0.80 | 0.36 | 0.850 |
| D1 | 172 | 0.78 | 0.99 | 0.983 | 0.65 | 0.99 | 0.948 |
| D2 | 20 | 0.85 | 0.13 | 0.925 | 0.65 | 0.12 | 0.802 |
| D2 | 40 | 0.88 | 0.26 | 0.928 | 0.75 | 0.27 | 0.838 |
| D2 | 50 | 0.70 | 0.26 | 0.798 | 0.60 | 0.27 | 0.720 |

**S2.** Undermind's written summary has no ranked list, so S2 could not be computed.
