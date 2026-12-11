# Can OpenAlex be used alone as the bibliographic source for systematic reviews?…

**Question:** Can OpenAlex be used alone as the bibliographic source for systematic reviews? Identify studies that empirically evaluate OpenAlex for searching or study identification in systematic reviews, scoping reviews, rapid reviews, meta-analyses or other evidence syntheses, for example by measuring how many of the included studies of published reviews OpenAlex covers or retrieves, by comparing OpenAlex with bibliographic databases such as MEDLINE/PubMed, Embase, Scopus or Web of Science, or by evaluating the completeness of its records (abstracts, references, indexing, metadata) for evidence-synthesis searching. Also identify systematic reviews, scoping reviews and meta-analyses of such evaluations. Only include papers that report empirical research on OpenAlex as a source for evidence-synthesis searching, or that are systematic reviews, scoping reviews or meta-analyses on this topic; exclude commentaries, editorials and narrative reviews. Include relevant studies regardless of their findings. Provide a ranked list of relevant papers, most relevant first, with titles and DOIs where available, and summarise the evidence. Aim for at least 20 relevant papers if available, and list every relevant paper you find; do not pad with irrelevant papers.

# OpenAlex **alone is not yet sufficient** for fully comprehensive **systematic review searching**.

OpenAlex can sometimes perform very well as a single source in bounded workflows, especially living-guideline surveillance, but the current empirical evidence does not support using it alone for exhaustive systematic reviews across topics and search modes.

## OpenAlex for Study Identification

The direct evidence splits into content coverage, actual search recall, and citation-search performance, and those are not interchangeable. High database coverage does not prove that a real reproducible search in OpenAlex will retrieve all eligible studies [[1.1]](https://consensus.app/papers/stansfield-dehdarirad-analyzing-the-utility-of-openalex-to-identify/w:e7defdbe-3331-40c8-9ac5-2c1411f51c68/) [[2.1]](https://consensus.app/papers/rajit-mcdonald-assessing-the-coverage-of-pubmed-embase-openalex/w:43fec7a0-dea6-4411-97fc-dd5ab995d7f2/) [[3.1]](https://consensus.app/papers/rajit-mcdonald-automated-evidence-surveillance-with-aienabled/w:37310d8a-218e-4b17-8dce-91602f73d6d0/).

| Evidence Strength | Claim |
|---|---|
| Evidence strength: Moderate (7/10) | **OpenAlex covers most included studies** in the two strongest direct case studies: 98.6% of included PCOS-guideline studies were present in OpenAlex, and 98% of 131 relevant diabetic-eye-screening records were present in OpenAlex [[2.1]](https://consensus.app/papers/rajit-mcdonald-assessing-the-coverage-of-pubmed-embase-openalex/w:43fec7a0-dea6-4411-97fc-dd5ab995d7f2/) [[1.2]](https://consensus.app/papers/stansfield-dehdarirad-analyzing-the-utility-of-openalex-to-identify/w:e7defdbe-3331-40c8-9ac5-2c1411f51c68/) |
| Evidence strength: Moderate (6/10) | **Actual OpenAlex searching retrieved slightly fewer studies** than raw coverage suggests: OpenAlex Boolean searching found 126/131 records initially and 123/131 on repeat after dataset changes, while the PCOS single-database surveillance study reported strong but not perfect recall in operational workflows [[1.3]](https://consensus.app/papers/stansfield-dehdarirad-analyzing-the-utility-of-openalex-to-identify/w:e7defdbe-3331-40c8-9ac5-2c1411f51c68/) [[1.4]](https://consensus.app/papers/stansfield-dehdarirad-analyzing-the-utility-of-openalex-to-identify/w:e7defdbe-3331-40c8-9ac5-2c1411f51c68/) [[3.1]](https://consensus.app/papers/rajit-mcdonald-automated-evidence-surveillance-with-aienabled/w:37310d8a-218e-4b17-8dce-91602f73d6d0/) |
| Evidence strength: Moderate (4/10) | **OpenAlex alone misses studies in supplementary workflows** such as citation searching, semantic retrieval, and full-text trial-linkage extraction, so evidence is not strong enough to support OpenAlex as a universal lone source [[4.1]](https://consensus.app/papers/rajit-du-automated-citation-searching-in-systematic-review/w:d38b9d05-0615-44eb-ada9-f06c79e98bbb/) [[5.1]](https://consensus.app/papers/schoot-coimbra-the-hunt-for-the-last-relevant-paper-blending-the/w:eac18f42-691d-47d9-9247-3af6c0a44bb4/) [[6.1]](https://consensus.app/papers/holt-smalheiser-enhancing-the-scope-of-the-trials-to-publications/w:8156dbac-985c-4406-82d2-4c0b42841984/) |

**Figure 1:** Strength of evidence on OpenAlex-only review searching

OpenAlex’s strongest standalone result comes from living-guideline surveillance in PCOS, where it had the highest coverage among PubMed, Embase, OpenAlex, and Semantic Scholar at 98.6%, and the unretrievable OpenAlex articles were all medium- or high-risk-of-bias rather than low-risk studies [[2.1]](https://consensus.app/papers/rajit-mcdonald-assessing-the-coverage-of-pubmed-embase-openalex/w:43fec7a0-dea6-4411-97fc-dd5ab995d7f2/) [[2.2]](https://consensus.app/papers/rajit-mcdonald-assessing-the-coverage-of-pubmed-embase-openalex/w:43fec7a0-dea6-4411-97fc-dd5ab995d7f2/) [[2.3]](https://consensus.app/papers/rajit-mcdonald-assessing-the-coverage-of-pubmed-embase-openalex/w:43fec7a0-dea6-4411-97fc-dd5ab995d7f2/) [[2.4]](https://consensus.app/papers/rajit-mcdonald-assessing-the-coverage-of-pubmed-embase-openalex/w:43fec7a0-dea6-4411-97fc-dd5ab995d7f2/). That supports OpenAlex as a plausible single source for some automated surveillance tasks, not as proof of exhaustive review-grade retrieval across domains [[2.4]](https://consensus.app/papers/rajit-mcdonald-assessing-the-coverage-of-pubmed-embase-openalex/w:43fec7a0-dea6-4411-97fc-dd5ab995d7f2/) [[3.2]](https://consensus.app/papers/rajit-mcdonald-automated-evidence-surveillance-with-aienabled/w:37310d8a-218e-4b17-8dce-91602f73d6d0/) [[3.3]](https://consensus.app/papers/rajit-mcdonald-automated-evidence-surveillance-with-aienabled/w:37310d8a-218e-4b17-8dce-91602f73d6d0/).

The other direct benchmark, a systematic-map case study on diabetic eye screening, found 128/131 relevant records present in OpenAlex and 126/131 retrieved by an OpenAlex Boolean search, with two additional relevant records found during screening [[1.2]](https://consensus.app/papers/stansfield-dehdarirad-analyzing-the-utility-of-openalex-to-identify/w:e7defdbe-3331-40c8-9ac5-2c1411f51c68/) [[1.3]](https://consensus.app/papers/stansfield-dehdarirad-analyzing-the-utility-of-openalex-to-identify/w:e7defdbe-3331-40c8-9ac5-2c1411f51c68/). But retrieval fell from 96% to 94% when repeated after removal of some closed-access abstracts, and the OpenAlex search returned far more records than the original review, raising workload and reproducibility concerns [[1.5]](https://consensus.app/papers/stansfield-dehdarirad-analyzing-the-utility-of-openalex-to-identify/w:e7defdbe-3331-40c8-9ac5-2c1411f51c68/) [[1.4]](https://consensus.app/papers/stansfield-dehdarirad-analyzing-the-utility-of-openalex-to-identify/w:e7defdbe-3331-40c8-9ac5-2c1411f51c68/) [[1.6]](https://consensus.app/papers/stansfield-dehdarirad-analyzing-the-utility-of-openalex-to-identify/w:e7defdbe-3331-40c8-9ac5-2c1411f51c68/) [[1.7]](https://consensus.app/papers/stansfield-dehdarirad-analyzing-the-utility-of-openalex-to-identify/w:e7defdbe-3331-40c8-9ac5-2c1411f51c68/).

## Research Arc

OpenAlex evidence-synthesis research has moved from citation-index benchmarking to direct review-search case studies.

- **Aug 2021**
  - 1 paper: [[7]](https://consensus.app/papers/shemilt-arno-costeffectiveness-of-microsoft-academic-graph-with/w:74e2d202-81b7-4c94-be7e-d5ac06cc858d/)
- **Jul 2023**
  - 1 paper: [[8]](https://consensus.app/papers/rajit-du-automated-citation-searching-in-systematic-review/w:bfd3da96-39da-48b8-a3cf-57721b094751/)
- **Jan 2024**
  - 1 paper: [[9]](https://consensus.app/papers/rajit-lan-an-open-source-web-application-for-automated/w:9de4dab8-01a1-45ca-b15d-a63a5463c007/)
- **Jun 2024**
  - 1 paper: [[10]](https://consensus.app/papers/gusenbauer-beyond-google-scholar-scopus-and-web-of-science-an/w:7858e746-195d-44c4-a410-ebd2e50b0734/)
- **Jan 2025**
  - 1 paper: [[4]](https://consensus.app/papers/rajit-du-automated-citation-searching-in-systematic-review/w:d38b9d05-0615-44eb-ada9-f06c79e98bbb/)
- **Apr 2025**
  - 1 paper: [[2]](https://consensus.app/papers/rajit-mcdonald-assessing-the-coverage-of-pubmed-embase-openalex/w:43fec7a0-dea6-4411-97fc-dd5ab995d7f2/)
- **Jun 2025**
  - 1 paper: [[11]](https://consensus.app/papers/holt-smalheiser-linking-trials-to-publications-enhancing-recall-by/w:54a33899-3bc3-4365-8cec-8fafddb2f886/)
- **Jul 2025**
  - 1 paper: [[1]](https://consensus.app/papers/stansfield-dehdarirad-analyzing-the-utility-of-openalex-to-identify/w:e7defdbe-3331-40c8-9ac5-2c1411f51c68/)
- **Sep 2025**
  - 1 paper: [[12]](https://consensus.app/papers/januário-nicolau-toward-reliable-forward-snowballing-in-systematic/w:277561d5-1048-4cee-939a-d53086209192/)
- **Oct 2025**
  - 1 paper: [[5]](https://consensus.app/papers/schoot-coimbra-the-hunt-for-the-last-relevant-paper-blending-the/w:eac18f42-691d-47d9-9247-3af6c0a44bb4/)
- **Dec 2025**
  - 2 papers: [[13]](https://consensus.app/papers/young-premji-openalex-product-review/w:47bb542a-6a27-4d6b-9449-a76af1991757/) [[14]](https://consensus.app/papers/walters-alternative-mechanisms-of-discovering-and/w:caebbf09-8d63-4400-b918-06f3b057046f/)
- **Mar 2026**
  - 1 paper: [[15]](https://consensus.app/papers/forchino-torres‐salinas-the-openalex-database-in-review-evaluating-its/w:b919f508-4771-40f8-aeb8-eb94f09e8bf5/)
- **Apr 2026**
  - 2 papers: [[6]](https://consensus.app/papers/holt-smalheiser-enhancing-the-scope-of-the-trials-to-publications/w:8156dbac-985c-4406-82d2-4c0b42841984/) [[16]](https://consensus.app/papers/achkar-gollub-a-largescale-crossdisciplinary-corpus-of/w:1958620a-c28c-417d-a54e-268842976c92/)
- **May 2026**
  - 2 papers: [[3]](https://consensus.app/papers/rajit-mcdonald-automated-evidence-surveillance-with-aienabled/w:37310d8a-218e-4b17-8dce-91602f73d6d0/) [[17]](https://consensus.app/papers/woelfle-fucile-ranked-indirect-citation-searching-in-systematic/w:3067b8b7-c1e3-4478-a65f-da9412cc1b23/)
- **Jun 2026**
  - 1 paper: [[18]](https://consensus.app/papers/premji-mcgill-a-comparison-of-preprint-search-aggregators/w:3b35d5ad-81e8-476b-b82c-e26a976f5149/)
- **Jul 2026**
  - 1 paper: [[19]](https://consensus.app/papers/buyuklieva-hera-two-vocabularies-one-phenomenon-metadata-bias-in/w:45bd402f-ba82-4e02-9442-0079ebc8a51b/)
- **Nov 2026**
  - 1 paper: [[20]](https://consensus.app/papers/petitjean-lavela-orchestrating-literature-landscaping-in-drug/w:a9a07a59-2fe9-4da7-9a42-8ea4ff406d71/)
**Figure 2:** Timeline of OpenAlex evidence-synthesis evaluation studies

The timeline shows a recent shift. Early work mostly assessed OpenAlex as a citation index or metadata source, while 2025–2026 studies began testing whether it can actually find included studies in real evidence-synthesis workflows. The arc is promising but still too thin and heterogeneous for a general yes.

## Citation and Supplementary Searching

OpenAlex has been evaluated more often as a supplementary citation resource than as a primary bibliographic database. A 27-review simulation across health, social policy, and environmental management found automated citation searching more precise than original strategies but worse on recall, leading to the conclusion that it is best used as a supplementary method when recall matters most [[4.2]](https://consensus.app/papers/rajit-du-automated-citation-searching-in-systematic-review/w:d38b9d05-0615-44eb-ada9-f06c79e98bbb/) [[4.3]](https://consensus.app/papers/rajit-du-automated-citation-searching-in-systematic-review/w:d38b9d05-0615-44eb-ada9-f06c79e98bbb/) [[4.4]](https://consensus.app/papers/rajit-du-automated-citation-searching-in-systematic-review/w:d38b9d05-0615-44eb-ada9-f06c79e98bbb/) [[4.1]](https://consensus.app/papers/rajit-du-automated-citation-searching-in-systematic-review/w:d38b9d05-0615-44eb-ada9-f06c79e98bbb/).

A newer methodological study built ranked indirect citation searching on OpenAlex and found slightly higher precision than unranked direct citation searching in one prospective case study, but only two extra articles were included after full text, with one found only by the older direct approach [[17.1]](https://consensus.app/papers/woelfle-fucile-ranked-indirect-citation-searching-in-systematic/w:3067b8b7-c1e3-4478-a65f-da9412cc1b23/) [[17.2]](https://consensus.app/papers/woelfle-fucile-ranked-indirect-citation-searching-in-systematic/w:3067b8b7-c1e3-4478-a65f-da9412cc1b23/) [[17.3]](https://consensus.app/papers/woelfle-fucile-ranked-indirect-citation-searching-in-systematic/w:3067b8b7-c1e3-4478-a65f-da9412cc1b23/). In software-engineering forward snowballing, inconsistent OpenAlex results contributed to the conclusion that relying on a single tool is insufficient for comprehensive, reproducible literature identification [[12.1]](https://consensus.app/papers/januário-nicolau-toward-reliable-forward-snowballing-in-systematic/w:277561d5-1048-4cee-939a-d53086209192/) [[12.2]](https://consensus.app/papers/januário-nicolau-toward-reliable-forward-snowballing-in-systematic/w:277561d5-1048-4cee-939a-d53086209192/) [[12.3]](https://consensus.app/papers/januário-nicolau-toward-reliable-forward-snowballing-in-systematic/w:277561d5-1048-4cee-939a-d53086209192/) [[12.4]](https://consensus.app/papers/januário-nicolau-toward-reliable-forward-snowballing-in-systematic/w:277561d5-1048-4cee-939a-d53086209192/).

| Use Case | What OpenAlex Was Tested For | Main Finding |
|---|---|---|
| Automated citation searching | Supplementary retrieval across 27 reviews | Higher precision, lower recall than standard searches [[4.3]](https://consensus.app/papers/rajit-du-automated-citation-searching-in-systematic-review/w:d38b9d05-0615-44eb-ada9-f06c79e98bbb/) [[4.1]](https://consensus.app/papers/rajit-du-automated-citation-searching-in-systematic-review/w:d38b9d05-0615-44eb-ada9-f06c79e98bbb/) |
| Ranked indirect citation searching | OpenAlex-based cited/citing/co-cited retrieval | Small added yield, not clearly superior alone [[17.1]](https://consensus.app/papers/woelfle-fucile-ranked-indirect-citation-searching-in-systematic/w:3067b8b7-c1e3-4478-a65f-da9412cc1b23/) [[17.3]](https://consensus.app/papers/woelfle-fucile-ranked-indirect-citation-searching-in-systematic/w:3067b8b7-c1e3-4478-a65f-da9412cc1b23/) |
| Forward snowballing | API-based citation retrieval in SE | Single-tool reliance judged insufficient [[12.1]](https://consensus.app/papers/januário-nicolau-toward-reliable-forward-snowballing-in-systematic/w:277561d5-1048-4cee-939a-d53086209192/) [[12.4]](https://consensus.app/papers/januário-nicolau-toward-reliable-forward-snowballing-in-systematic/w:277561d5-1048-4cee-939a-d53086209192/) |
| Broad citation-index coverage | Backward/forward citation coverage across 59 indices | OpenAlex is relevant enough to evaluate, but multiple indices can bridge gaps [[10.1]](https://consensus.app/papers/gusenbauer-beyond-google-scholar-scopus-and-web-of-science-an/w:7858e746-195d-44c4-a410-ebd2e50b0734/) [[10.2]](https://consensus.app/papers/gusenbauer-beyond-google-scholar-scopus-and-web-of-science-an/w:7858e746-195d-44c4-a410-ebd2e50b0734/) |

**Figure 3:** Supplementary citation-search roles evaluated for OpenAlex

The broadest citation-index comparison did not test systematic-review recall directly, but it is still informative. It evaluated 59 databases to guide knowledge synthesis and concluded that multiple capable citation indices are likely to bridge individual coverage gaps better than a single source [[10.1]](https://consensus.app/papers/gusenbauer-beyond-google-scholar-scopus-and-web-of-science-an/w:7858e746-195d-44c4-a410-ebd2e50b0734/) [[10.3]](https://consensus.app/papers/gusenbauer-beyond-google-scholar-scopus-and-web-of-science-an/w:7858e746-195d-44c4-a410-ebd2e50b0734/) [[10.2]](https://consensus.app/papers/gusenbauer-beyond-google-scholar-scopus-and-web-of-science-an/w:7858e746-195d-44c4-a410-ebd2e50b0734/) [[10.4]](https://consensus.app/papers/gusenbauer-beyond-google-scholar-scopus-and-web-of-science-an/w:7858e746-195d-44c4-a410-ebd2e50b0734/).

## Metadata, Indexing, and Interface Limits

Several narrower studies show why strong coverage does not automatically translate into complete retrieval. In preprint evidence synthesis, OpenAlex had the highest overall preprint coverage among tested sources and covered over 92% of medRxiv benchmarks, yet still lacked some desirable search features such as controlled vocabulary, multi-line searching, and selective handling of exact-term logic [[18.1]](https://consensus.app/papers/premji-mcgill-a-comparison-of-preprint-search-aggregators/w:3b35d5ad-81e8-476b-b82c-e26a976f5149/) [[18.2]](https://consensus.app/papers/premji-mcgill-a-comparison-of-preprint-search-aggregators/w:3b35d5ad-81e8-476b-b82c-e26a976f5149/) [[18.3]](https://consensus.app/papers/premji-mcgill-a-comparison-of-preprint-search-aggregators/w:3b35d5ad-81e8-476b-b82c-e26a976f5149/) [[18.4]](https://consensus.app/papers/premji-mcgill-a-comparison-of-preprint-search-aggregators/w:3b35d5ad-81e8-476b-b82c-e26a976f5149/).

In trial-publication linking, adding OpenAlex increased identified articles, including non-PubMed journals, but OpenAlex full-text search recovered only 43% of NCT mentions found in PubMed and 46% of those found in EuroPMC, leading to the explicit conclusion that OpenAlex would not suffice as a single comprehensive source for that task [[6.2]](https://consensus.app/papers/holt-smalheiser-enhancing-the-scope-of-the-trials-to-publications/w:8156dbac-985c-4406-82d2-4c0b42841984/) [[6.3]](https://consensus.app/papers/holt-smalheiser-enhancing-the-scope-of-the-trials-to-publications/w:8156dbac-985c-4406-82d2-4c0b42841984/) [[6.4]](https://consensus.app/papers/holt-smalheiser-enhancing-the-scope-of-the-trials-to-publications/w:8156dbac-985c-4406-82d2-4c0b42841984/) [[6.1]](https://consensus.app/papers/holt-smalheiser-enhancing-the-scope-of-the-trials-to-publications/w:8156dbac-985c-4406-82d2-4c0b42841984/).

Large-scale infrastructure work also shows both promise and limitations. A cross-disciplinary corpus of 301,871 systematic reviews was built from OpenAlex metadata and reference lists, and normalized review queries were executed in OpenAlex to support retrieval benchmarking [[16.1]](https://consensus.app/papers/achkar-gollub-a-largescale-crossdisciplinary-corpus-of/w:1958620a-c28c-417d-a54e-268842976c92/) [[16.2]](https://consensus.app/papers/achkar-gollub-a-largescale-crossdisciplinary-corpus-of/w:1958620a-c28c-417d-a54e-268842976c92/) [[16.3]](https://consensus.app/papers/achkar-gollub-a-largescale-crossdisciplinary-corpus-of/w:1958620a-c28c-417d-a54e-268842976c92/). But this is a benchmarking resource built on OpenAlex-resolved references and simplified query approximations, not a direct validation that OpenAlex alone can replace conventional databases for review searching [[16.2]](https://consensus.app/papers/achkar-gollub-a-largescale-crossdisciplinary-corpus-of/w:1958620a-c28c-417d-a54e-268842976c92/) [[16.4]](https://consensus.app/papers/achkar-gollub-a-largescale-crossdisciplinary-corpus-of/w:1958620a-c28c-417d-a54e-268842976c92/) [[16.3]](https://consensus.app/papers/achkar-gollub-a-largescale-crossdisciplinary-corpus-of/w:1958620a-c28c-417d-a54e-268842976c92/).

### Key Figures

Two figures are especially useful because they show the gap between a methodological benchmark and an operational retrieval benchmark. One summarizes retrieval from normalized systematic-review queries in an OpenAlex-derived corpus, and the other compares automated citation-search performance against reference review strategies across many reviews [[16.3]](https://consensus.app/papers/achkar-gollub-a-largescale-crossdisciplinary-corpus-of/w:1958620a-c28c-417d-a54e-268842976c92/) [[4.5]](https://consensus.app/papers/rajit-du-automated-citation-searching-in-systematic-review/w:d38b9d05-0615-44eb-ada9-f06c79e98bbb/) [[4.4]](https://consensus.app/papers/rajit-du-automated-citation-searching-in-systematic-review/w:d38b9d05-0615-44eb-ada9-f06c79e98bbb/). Together they help separate broad benchmarking infrastructure from direct evidence about recall in live review workflows.

Summary retrieval metrics for proof-of-concept query execution. [[16]](https://consensus.app/papers/achkar-gollub-a-largescale-crossdisciplinary-corpus-of/w:1958620a-c28c-417d-a54e-268842976c92/)

*How to read: This table summarizes retrieval metrics from executing normalized review queries in the corpus. Compare the reported retrieval measures across the proof-of-concept runs.*
**Figure 4:** Baseline OpenAlex retrieval metrics in review corpus

Performance (precision, F1 score, F2 score, and F3 score) of automated citation searching vs reference systematic review search strategies [[4]](https://consensus.app/papers/rajit-du-automated-citation-searching-in-systematic-review/w:d38b9d05-0615-44eb-ada9-f06c79e98bbb/)

*How to read: This table compares performance metrics for automated citation searching and reference strategies. Read across the metric columns to compare precision and recall patterns.*
**Figure 5:** Citation-search performance versus reference review strategies

## Ranked Relevant Papers

Only 11 relevant papers were supplied and verified here, so the list should stop at 11 rather than be padded.

| Rank | Paper | Why It Is Relevant | DOI |
|---|---|---|---|
| 1 | *Assessing the coverage of PubMed, Embase, OpenAlex, and Semantic Scholar for automated single-database searches in living guideline evidence surveillance: a case study of the international polycystic ovary syndrome guidelines 2023* | Strongest direct single-database benchmark of OpenAlex coverage versus PubMed and Embase for evidence surveillance [[2.5]](https://consensus.app/papers/rajit-mcdonald-assessing-the-coverage-of-pubmed-embase-openalex/w:43fec7a0-dea6-4411-97fc-dd5ab995d7f2/) [[2.1]](https://consensus.app/papers/rajit-mcdonald-assessing-the-coverage-of-pubmed-embase-openalex/w:43fec7a0-dea6-4411-97fc-dd5ab995d7f2/) [[2.4]](https://consensus.app/papers/rajit-mcdonald-assessing-the-coverage-of-pubmed-embase-openalex/w:43fec7a0-dea6-4411-97fc-dd5ab995d7f2/) | 10.1016/j.jclinepi.2025.111789 |
| 2 | *Analyzing the Utility of Openalex to Identify Studies for Systematic Reviews: Methods and a Case Study* | Direct systematic-review case study measuring OpenAlex presence and Boolean retrieval of known relevant studies [[1.8]](https://consensus.app/papers/stansfield-dehdarirad-analyzing-the-utility-of-openalex-to-identify/w:e7defdbe-3331-40c8-9ac5-2c1411f51c68/) [[1.2]](https://consensus.app/papers/stansfield-dehdarirad-analyzing-the-utility-of-openalex-to-identify/w:e7defdbe-3331-40c8-9ac5-2c1411f51c68/) [[1.3]](https://consensus.app/papers/stansfield-dehdarirad-analyzing-the-utility-of-openalex-to-identify/w:e7defdbe-3331-40c8-9ac5-2c1411f51c68/) | 10.1002/cesm.70038 |
| 3 | *Automated citation searching in systematic review production: A simulation study* | Multi-review empirical evaluation of OpenAlex-based automated citation searching as a supplementary evidence-synthesis method [[4.2]](https://consensus.app/papers/rajit-du-automated-citation-searching-in-systematic-review/w:d38b9d05-0615-44eb-ada9-f06c79e98bbb/) [[4.3]](https://consensus.app/papers/rajit-du-automated-citation-searching-in-systematic-review/w:d38b9d05-0615-44eb-ada9-f06c79e98bbb/) [[4.1]](https://consensus.app/papers/rajit-du-automated-citation-searching-in-systematic-review/w:d38b9d05-0615-44eb-ada9-f06c79e98bbb/) | 10.1017/rsm.2024.15 |
| 4 | *Automated evidence surveillance with AI-enabled preranking with cutoff in living guideline maintenance: a simulation study* | Tests OpenAlex within single-database living-guideline maintenance workflows and quantifies recall-efficiency tradeoffs [[3.4]](https://consensus.app/papers/rajit-mcdonald-automated-evidence-surveillance-with-aienabled/w:37310d8a-218e-4b17-8dce-91602f73d6d0/) [[3.5]](https://consensus.app/papers/rajit-mcdonald-automated-evidence-surveillance-with-aienabled/w:37310d8a-218e-4b17-8dce-91602f73d6d0/) [[3.1]](https://consensus.app/papers/rajit-mcdonald-automated-evidence-surveillance-with-aienabled/w:37310d8a-218e-4b17-8dce-91602f73d6d0/) | 10.1016/j.jclinepi.2026.112349 |
| 5 | *Beyond Google Scholar, Scopus, and Web of Science: An evaluation of the backward and forward citation coverage of 59 databases' citation indices* | Broad empirical comparison relevant to OpenAlex as a citation-search source for systematic reviews and meta-analyses [[10.1]](https://consensus.app/papers/gusenbauer-beyond-google-scholar-scopus-and-web-of-science-an/w:7858e746-195d-44c4-a410-ebd2e50b0734/) [[10.3]](https://consensus.app/papers/gusenbauer-beyond-google-scholar-scopus-and-web-of-science-an/w:7858e746-195d-44c4-a410-ebd2e50b0734/) [[10.2]](https://consensus.app/papers/gusenbauer-beyond-google-scholar-scopus-and-web-of-science-an/w:7858e746-195d-44c4-a410-ebd2e50b0734/) | 10.1002/jrsm.1729 |
| 6 | *The hunt for the last relevant paper: blending the best of humans and AI* | Tests semantic OpenAlex searching inside a hybrid systematic-review workflow and shows OpenAlex-only AI pipelines still miss studies [[5.2]](https://consensus.app/papers/schoot-coimbra-the-hunt-for-the-last-relevant-paper-blending-the/w:eac18f42-691d-47d9-9247-3af6c0a44bb4/) [[5.1]](https://consensus.app/papers/schoot-coimbra-the-hunt-for-the-last-relevant-paper-blending-the/w:eac18f42-691d-47d9-9247-3af6c0a44bb4/) [[5.3]](https://consensus.app/papers/schoot-coimbra-the-hunt-for-the-last-relevant-paper-blending-the/w:eac18f42-691d-47d9-9247-3af6c0a44bb4/) | 10.1080/20008066.2025.2546214 |
| 7 | *A comparison of preprint search aggregators: comprehensive identification of preprints in the information retrieval stage of evidence syntheses* | Evidence-synthesis-oriented evaluation of OpenAlex coverage and search functionality for preprint retrieval [[18.1]](https://consensus.app/papers/premji-mcgill-a-comparison-of-preprint-search-aggregators/w:3b35d5ad-81e8-476b-b82c-e26a976f5149/) [[18.3]](https://consensus.app/papers/premji-mcgill-a-comparison-of-preprint-search-aggregators/w:3b35d5ad-81e8-476b-b82c-e26a976f5149/) [[18.5]](https://consensus.app/papers/premji-mcgill-a-comparison-of-preprint-search-aggregators/w:3b35d5ad-81e8-476b-b82c-e26a976f5149/) | 10.1017/rsm.2026.10101 |
| 8 | *Enhancing the scope of the Trials to Publications tool by identifying ClinicalTrial.gov registry mentions in full-text* | Evaluates OpenAlex full-text search for trial-publication identification relevant to evidence synthesis [[6.2]](https://consensus.app/papers/holt-smalheiser-enhancing-the-scope-of-the-trials-to-publications/w:8156dbac-985c-4406-82d2-4c0b42841984/) [[6.4]](https://consensus.app/papers/holt-smalheiser-enhancing-the-scope-of-the-trials-to-publications/w:8156dbac-985c-4406-82d2-4c0b42841984/) [[6.1]](https://consensus.app/papers/holt-smalheiser-enhancing-the-scope-of-the-trials-to-publications/w:8156dbac-985c-4406-82d2-4c0b42841984/) | 10.1186/s13063-026-09747-8 |
| 9 | *Ranked (In)direct Citation Searching in Systematic Reviews: A methodological case study* | OpenAlex-based methodological evaluation of ranked citation-search workflows for systematic reviews [[17.4]](https://consensus.app/papers/woelfle-fucile-ranked-indirect-citation-searching-in-systematic/w:3067b8b7-c1e3-4478-a65f-da9412cc1b23/) [[17.1]](https://consensus.app/papers/woelfle-fucile-ranked-indirect-citation-searching-in-systematic/w:3067b8b7-c1e3-4478-a65f-da9412cc1b23/) [[17.3]](https://consensus.app/papers/woelfle-fucile-ranked-indirect-citation-searching-in-systematic/w:3067b8b7-c1e3-4478-a65f-da9412cc1b23/) | 10.64898/2026.05.26.26354093 |
| 10 | *Toward Reliable Forward Snowballing in Systematic Literature Reviews: A Comparative Study and Framework Proposal* | Compares OpenAlex with other tools for forward snowballing in SLRs and concludes single-tool reliance is insufficient [[12.1]](https://consensus.app/papers/januário-nicolau-toward-reliable-forward-snowballing-in-systematic/w:277561d5-1048-4cee-939a-d53086209192/) [[12.2]](https://consensus.app/papers/januário-nicolau-toward-reliable-forward-snowballing-in-systematic/w:277561d5-1048-4cee-939a-d53086209192/) [[12.4]](https://consensus.app/papers/januário-nicolau-toward-reliable-forward-snowballing-in-systematic/w:277561d5-1048-4cee-939a-d53086209192/) | 10.5753/sbes.2025.11559 |
| 11 | *A Large-Scale, Cross-Disciplinary Corpus of Systematic Reviews* | OpenAlex-based benchmarking resource for review retrieval, useful but indirect evidence on OpenAlex searching [[16.1]](https://consensus.app/papers/achkar-gollub-a-largescale-crossdisciplinary-corpus-of/w:1958620a-c28c-417d-a54e-268842976c92/) [[16.3]](https://consensus.app/papers/achkar-gollub-a-largescale-crossdisciplinary-corpus-of/w:1958620a-c28c-417d-a54e-268842976c92/) [[16.5]](https://consensus.app/papers/achkar-gollub-a-largescale-crossdisciplinary-corpus-of/w:1958620a-c28c-417d-a54e-268842976c92/) | 10.48550/arxiv.2604.22864 |

**Figure 6:** Ranked empirical studies of OpenAlex for evidence synthesis

## Bottom Line

The evidence does not justify OpenAlex alone as the bibliographic source for fully comprehensive systematic reviews. The most favorable studies show very high coverage and sometimes high recall in constrained settings, but other evaluations show missed studies, unstable retrieval after data changes, feature limitations, incomplete full-text extraction, and better performance when OpenAlex is combined with other databases or methods [[2.4]](https://consensus.app/papers/rajit-mcdonald-assessing-the-coverage-of-pubmed-embase-openalex/w:43fec7a0-dea6-4411-97fc-dd5ab995d7f2/) [[1.4]](https://consensus.app/papers/stansfield-dehdarirad-analyzing-the-utility-of-openalex-to-identify/w:e7defdbe-3331-40c8-9ac5-2c1411f51c68/) [[4.1]](https://consensus.app/papers/rajit-du-automated-citation-searching-in-systematic-review/w:d38b9d05-0615-44eb-ada9-f06c79e98bbb/) [[5.3]](https://consensus.app/papers/schoot-coimbra-the-hunt-for-the-last-relevant-paper-blending-the/w:eac18f42-691d-47d9-9247-3af6c0a44bb4/) [[6.1]](https://consensus.app/papers/holt-smalheiser-enhancing-the-scope-of-the-trials-to-publications/w:8156dbac-985c-4406-82d2-4c0b42841984/) [[12.4]](https://consensus.app/papers/januário-nicolau-toward-reliable-forward-snowballing-in-systematic/w:277561d5-1048-4cee-939a-d53086209192/).

No qualifying systematic review, scoping review, or meta-analysis specifically synthesizing empirical evaluations of OpenAlex for evidence-synthesis searching was verified in the supplied evidence. The single most important shift is that OpenAlex has moved from being a general open bibliographic graph to a directly tested candidate source for review workflows; the biggest open question is whether its high coverage can be reproduced as consistently high, stable, and workload-manageable recall across many review topics and search types.
 
_These search results were found and analyzed using Consensus, an AI-powered search engine for research. Try it at https://consensus.app. © 2026 Consensus NLP, Inc. Personal, non-commercial use only; redistribution requires copyright holders’ consent._
 
## References
 
`1.` Stansfield C, Dehdarirad H, Thomas J, Mathew S, O’Mara-Eves A. Analyzing the Utility of Openalex to Identify Studies for Systematic Reviews: Methods and a Case Study. *Cochrane Evidence Synthesis and Methods.* 2025;3:e70038-e70038. doi:10.1002/cesm.70038 · [Access through your institution]([redacted resolver])
 
> [1.1] Procedures were developed to investigate OpenAlex's content coverage and capture, focusing on: (1) availability of relevant research records; (2) retrieval of relevant records from a Boolean search of OpenAlex (3) retrieval of relevant records from combining a PubMed Boolean search with a citations and related -items search of OpenAlex, and (4) efficient estimation of relevant records not identified elsewhere. (Methods)
 
> [1.2] The original systematic review searches yielded 131 relevant records and 128 (98%) of these are present in OpenAlex. (Results)
 
> [1.3] OpenAlex Boolean searches retrieved 126 (96%) of the 131 records, and partial screening yielded two relevant records not previously known to the review team. (Results)
 
> [1.4] Retrieval was reduced to 123 (94%) when the searches were repeated in March 2025. (Results)
 
> [1.5] The searches were conducted in July 2024 and repeated in March 2025 following removal of certain closed access abstracts from the OpenAlex data set. (Results)
 
> [1.6] However, the volume of records from the OpenAlex Boolean search was considerably greater than assessed for the original systematic map. (Results)
 
> [1.7] However, further investigation is needed into machine learning methods for efficiently managing the volume of records from search results. (Conclusion)
 
> [1.8] We present an approach to measure the utility of OpenAlex as part of undertaking a systematic review, and present findings in the context of undertaking a systematic map on the implementation of diabetic eye screening. (Abstract)
 
`2.` Rajit D, McDonald SJ, Tay CT, Du L, Enticott J, Teede HJ. Assessing the coverage of PubMed, Embase, OpenAlex, and Semantic Scholar for automated single-database searches in living guideline evidence surveillance: a case study of the international polycystic ovary syndrome guidelines 2023. *Journal of Clinical Epidemiology.* 2025;183:111789-111789. doi:10.1016/j.jclinepi.2025.111789 · [Access through your institution]([redacted resolver])
 
> [2.1] Results: OpenAlex had the best coverage (98.6%), followed by Semantic Scholar (98.3%), Embase (96.8%), and PubMed (93.0%). (Abstract)
 
> [2.2] All articles that were not retrievable from OpenAlex and Semantic Scholar were either assessed as medium or high RoB. (Abstract)
 
> [2.3] In contrast, both Embase and PubMed missed articles that were of high quality (low RoB). (Abstract)
 
> [2.4] Conclusion: OpenAlex should be considered a single source for automated evidence retrieval in living guideline development, due to high coverage, and low risk of missing high-quality articles. (Abstract)
 
> [2.5] Our study aimed to evaluate the feasibility of using only PubMed, Embase, OpenAlex, or Semantic Scholar in automatically retrieving articles that were included in a high-quality international guideline - the 2023 international polycystic ovary syndrome (PCOS) guidelines. (Abstract)
 
`3.` Rajit D, McDonald SJ, Du L, Teede HJ, Enticott J. Automated evidence surveillance with AI-enabled preranking with cutoff in living guideline maintenance: a simulation study. *Journal of Clinical Epidemiology.* 2026;197:112349-112349. doi:10.1016/j.jclinepi.2026.112349 · [Access through your institution]([redacted resolver])
 
> [3.1] Results: Across 38 eligible topics (854 articles), overarching searches outperformed topic-specific searches at guideline level for both recall (92%-96% vs 76%-89%) and efficiency, reducing overall screening workload by 63%-70% and requiring teams to screen 28-48 articles per relevant study vs 76-160 between comparable databases (Embase, Medline). (Abstract)
 
> [3.2] Conclusion: Single database overarching searches outperform single database topic-specific searches and should be considered during guideline maintenance when most of the guideline needs updating. (Abstract)
 
> [3.3] While topic-specific searches may be more efficient in instances where only a few areas need to be updated, using a single database approach may result in lower recall. (Abstract)
 
> [3.4] Our study aimed to simulate and evaluate the performance and efficiency of various single database evidence retrieval workflows augmented by artificial intelligence (AI)-enabled preranking with cutoff for living guideline development and maintenance. (Abstract)
 
> [3.5] Simulations were run across four databases (Medline, Embase, PubMed, and OpenAlex) to identify the peer-reviewed articles included in the guidelines. (Abstract)
 
`4.` Rajit D, Du L, Teede HJ, Enticott J. Automated citation searching in systematic review production: A simulation study. *Research Synthesis Methods.* 2025;16:211-227. doi:10.1017/rsm.2024.15 · [Access through your institution]([redacted resolver])
 
> [4.1] Automated citation searching is best used as a supplementary search strategy in systematic review production where recall is more important that precision, due to inferior recall and F3 score. (Abstract)
 
> [4.2] - Our work simulated automated citation searching across 27 systematic reviews across three different study areas (biomedical sciences/health, social policy, and environmental management) and two different bibliographic aggregators (OpenAlex and Semantic Scholar). (Results)
 
> [4.3] - The method outperformed standard search strategies in terms of efficiently retrieving articles that are relevant to a systematic review question efficiently (measured by precision) but was not effective in retrieving all possible relevant articles as a whole (measured by recall). (Results)
 
> [4.4] Automated citation searching outperformed the reference standard in terms of precision (p < 0.05) and F1 score (p < 0.05) but failed to outperform in terms of recall (p < 0.05) and F3 score (p < 0.05). (Abstract)
 
> [4.5] Performance, measured by recall (proportion of relevant articles identified), precision (proportion of relevant articles identified from all articles identified), and F1-F3 scores (weighted average of recall and precision), was compared to the performance of search strategies originally employed by each systematic review. (Abstract)
 
`5.` Van De Schoot R, Coimbra BM, Evenhuis T, et al. The hunt for the last relevant paper: blending the best of humans and AI. *European Journal of Psychotraumatology.* 2025;16:2546214-2546214. doi:10.1080/20008066.2025.2546214 · [Access through your institution]([redacted resolver])
 
> [5.1] Lastly, as shown in Figure 6, several records were not identified through the OpenAlex pipeline, indicating that relying solely on AI-aided approaches does not resolve the problem of missing important studies. (Results)
 
> [5.2] While traditional search methods are labour-intensive, modern AI-aided approaches have the potential to act as a powerful 'super-assistant' during both the searching and screening phases.Objective: This paper evaluates how a combined, open-source approach - merging traditional and AI-aided search and screening methods - can help identify all relevant literature up to the 'last relevant paper' for a systematic review on post-traumatic stress symptom (PTSS) trajectories after traumatic events.Method: We applied eight search strategies, including database searches, snowballing, full-text retrieval, and semantic search via OpenAlex. (Abstract)
 
> [5.3] Thus, only by combining multiple methods were we able to uncover all relevant studies. (Results)
 
`6.` Holt AW, Smalheiser NR. Enhancing the scope of the Trials to Publications tool by identifying ClinicalTrial.gov registry mentions in full-text. *Trials.* 2026;27:425. doi:10.1186/s13063-026-09747-8 · [Access through your institution]([redacted resolver])
 
> [6.1] Thus, OpenAlex would not suffice as a single comprehensive source of information for extracting NCT numbers. (Results)
 
> [6.2] Including the three additional sources (i.e., EuroPMC full-text, Trial Background articles and OpenAlex) increased the number of unique articles to 12,404, which is 66.1% over baseline. (Results)
 
> [6.3] The set of publications identified via querying OpenAlex included some linked results publications arising from PubMed and PubMed Central, as well as from clinical journals that are not indexed in PubMed, e.g., regional and foreign-language journals, including review articles and other diverse types of publications as well (e.g., book chapters) that discuss the trials. (Results)
 
> [6.4] Interestingly, as shown in Additional file 1, despite its wide scope, OpenAlex does not appear to have full coverage of PubMed or PubMed Central article texts, since only 43% and 46% of NCT mentions retrieved from PubMed and EuroPMC, respectively, were also retrieved from queries to OpenAlex.org with full-text search. (Results)
 
`7.` Shemilt I, Arno A, Thomas J, et al. Cost-effectiveness of Microsoft Academic Graph with machine learning for automated study identification in a living map of coronavirus disease 2019 (COVID-19) research. *Wellcome Open Research.* 2021;6:210-210. doi:10.12688/wellcomeopenres.17141.2 · [Access through your institution]([redacted resolver])
 
`8.` Rajit D, Du L, Teede HJ, Callander EJ, Enticott J. Automated Citation Searching in Systematic Review Production: A Simulation Study Protocol and Framework. *Authorea.* 2023. doi:10.22541/au.169028985.56828301/v1
 
`9.` Rajit D, Lan D, Helena T, Joanne E. An Open Source Web Application for Automated Citation Searching via Semantic Scholar and OpenAlex. *Monash University.* 2024. doi:10.26180/26785558
 
`10.` Gusenbauer M. Beyond Google Scholar, Scopus, and Web of Science: An evaluation of the backward and forward citation coverage of 59 databases' citation indices. *Research Synthesis Methods.* 2024;15:802-817. doi:10.1002/jrsm.1729 · [Access through your institution]([redacted resolver])
 
> [10.1] Therefore, this study evaluates the citation coverage of the citation indices of 59 databases, encompassing the widely used Google Scholar, Scopus, and Web of Science alongside many others never previously analyzed, such as the emerging Lens, Scite, Dimensions, and OpenAlex or the subject-specific PubMed and JSTOR. (Abstract)
 
> [10.2] Selecting multiple capable citation indices will likely bridge coverage gaps in individual indices and thus better satisfy the exhaustiveness criterion of knowledge synthesis. (Discussion)
 
> [10.3] The findings will help scholars conducting systematic reviews, meta-analyses, and bibliometric analyses to select the most suitable databases for citation searching. (Abstract)
 
> [10.4] Thus, with new efficiencies in effective deduplication and dataset organization, the additionally identified BWC references may improve BWC search comprehensiveness enough to warrant the extra effort required to search multiple indices -a procedure that is increasingly advocated among knowledge synthesis specialists. (Discussion)
 
`11.` Holt AW, Smalheiser NR. Linking Trials to Publications: Enhancing Recall by Identifying Trial Registry Mentions in Full-Text. *medRxiv.* 2025;27. doi:10.1101/2025.06.09.25329285
 
`12.` Januário J, Nicolau MI, Felizardo KR, Pereira JA. Toward Reliable Forward Snowballing in Systematic Literature Reviews: A Comparative Study and Framework Proposal. *Simpósio Brasileiro de Engenharia de Software (SBES).* 2025. doi:10.5753/sbes.2025.11559
 
> [12.1] For Semantic Scholar and OpenAlex, data collection was performed using their publicly available APIs. (Body)
 
> [12.2] This data collection approach ensured consistent handling of the seed article in all state-of-the-art tools, enabling a fair and reliable comparison of metadata richness, the quality of retrieved scientific databases, and the accuracy in retrieving relevant articles. (Body)
 
> [12.3] The absence of results from OpenAlex, ResearchRabbit, and Litmaps, combined with the limited coverage of Semantic Scholar, highlights significant inconsistencies across platforms. (Body)
 
> [12.4] These findings suggest that relying on a single tool may not be sufficient for comprehensive and consistent literature identification, reinforcing the need to combine multiple sources to support robust and reproducible SLR processes. (Body)
 
`13.` Young J, Premji Z. OpenAlex (product review). *Journal of the Canadian Health Libraries Association / Journal de l Association de bilbiothèques de la santé du Canada.* 2025;46:130 - 137. doi:10.29173/jchla29885 · [Access through your institution]([redacted resolver])
 
`14.` Walters WH. Alternative mechanisms of discovering and accessing the economics literature. *Business Information Review.* 2025;43:9-13. doi:10.1177/02663821251413486 · [Access through your institution]([redacted resolver])
 
`15.` Forchino MV, Torres‐Salinas D. The OpenAlex database in review: Evaluating its applications, capabilities, and limitations. *Journal of Informetrics.* 2026;20:101800-101800. doi:10.1016/j.joi.2026.101800 · [Access through your institution]([redacted resolver])
 
`16.` Achkar P, Gollub T, Simons A, Scells H, Potthast M. A Large-Scale, Cross-Disciplinary Corpus of Systematic Reviews. *arXiv.* 2026;abs/2604.22864. doi:10.48550/arxiv.2604.22864
 
> [16.1] We present Webis-SR4ALL-26, a large-scale, cross-disciplinary corpus of 301,871 systematic reviews spanning all scientific fields as covered by OpenAlex. (Abstract)
 
> [16.2] Using a multistage pre-processing pipeline, we link reviews to resolved OpenAlex metadata and reference lists and extract, when explicitly reported, structured method artifacts relevant to retrieval and screening. (Abstract)
 
> [16.3] To demonstrate one concrete use case, we report large-scale baseline retrieval signals by executing normalized search strategies in OpenAlex and comparing retrieved sets to resolved reference lists. (Abstract)
 
> [16.4] For systematic reviews that report a search strategy, whether as explicit Boolean queries or keyword lists, we construct a canonical Boolean representation as a minimal approximation of the reported strategy for execution in OpenAlex. (Introduction)
 
> [16.5] Candidate systematic reviews were retrieved from the OpenAlex database on September 30, 2025. (Methods)
 
`17.` Woelfle T, Fucile G, Hirt J, et al. Ranked (In)direct Citation Searching in Systematic Reviews: A methodological case study. *medRxiv.* 2026. doi:10.64898/2026.05.26.26354093
 
> [17.1] Automated RICS collected and ranked cited, citing, co-cited, and co-citing literature of seed references from OpenAlex database and applied an empirical rank cut-off to approximate the volume of UDCS results. (Abstract)
 
> [17.2] Title/abstract screening in the case study showed a precision (number needed to read) of 1.8% (57) for UDCS and 2.1% (48) for RICS results. (Abstract)
 
> [17.3] After full text screening, two additional articles were included for review, one of which was identified by UDCS and RICS, and one exclusively by UDCS. (Abstract)
 
> [17.4] To prime RICS research, we developed the open-source Co*Citation Network application and assessed parallel supplementary UDCS and RICS retrospectively in three completed SRs and prospectively in one case study. (Abstract)
 
`18.` Premji Z, McGill S, Riegelman A. A comparison of preprint search aggregators: comprehensive identification of preprints in the information retrieval stage of evidence syntheses. *Research Synthesis Methods.* 2026;17:1118-1143. doi:10.1017/rsm.2026.10101 · [Access through your institution]([redacted resolver])
 
> [18.1] OpenAlex had the highest coverage of preprints among the sources we tested. (Results)
 
> [18.2] As of October 31, 2024, it contained 6,398,000 preprint records. (Results)
 
> [18.3] In medRxiv coverage tests, OpenAlex had 94.44% and 92.4% of the total and 2022 coverage compared to the original server counts. (Results)
 
> [18.4] For desirable features, it provides the ability to limit to specific servers and publication dates, proximity searching, and wildcards, but lacks multi-line searches, controlled vocabulary, links to the final publication, and the ability to exclude published preprints. (Results)
 
> [18.5] For this reason, we recommend Europe PMC, Lens.org, and OpenAlex. (Results)
 
`19.` Buyuklieva B, Hera V. Two Vocabularies, One Phenomenon: Metadata Bias in AI Evidence Synthesis on Fertility Decline. *arXiv.* 2026;abs/2607.09409. doi:10.48550/arxiv.2607.09409
 
`20.` Petitjean TM, Lavela OV, Sin JW, et al. Orchestrating literature landscaping in drug discovery by coupling citation expansion with large language models. *ChemRxiv.* 2026. doi:10.26434/chemrxiv.15011880/v1
