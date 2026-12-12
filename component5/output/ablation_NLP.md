# Component 5 — Ablation Results: NLP

**Domain:** NLP  
**Gap source:** `04_fuse_and_rank.py` (FAISS-ranked, top-75 per setting)  
**Validation:** Post-cutoff co-mention check (lenient, OLDCODE methodology)  
**Canonical source:** `E:\CAP\c2_full_bundle\c2_full_bundle\preprocessing\output`  
**Generated:** 2026-12-11 23:17:44  

## Hit Rate by Setting × Cutoff

| Setting | Cutoff 2021 | Cutoff 2022 | Cutoff 2023 |
|---|---|---|---|
| α=0.0 (semantic-only) | 90.7% (68/75) [82.0%, 95.4%] | **88.0% (66/75) [78.7%, 93.6%]** | **86.7% (65/75) [77.2%, 92.6%]** |
| α=0.25 | 80.0% (60/75) [69.6%, 87.5%] | 72.0% (54/75) [61.0%, 80.9%] | 68.0% (51/75) [56.8%, 77.5%] |
| α=0.5 (default) | 80.0% (60/75) [69.6%, 87.5%] | 72.0% (54/75) [61.0%, 80.9%] | 70.7% (53/75) [59.6%, 79.8%] |
| α=0.75 | 70.7% (53/75) [59.6%, 79.8%] | 64.0% (48/75) [52.7%, 73.9%] | 57.3% (43/75) [46.1%, 67.9%] |
| α=1.0 (structural-only) | 41.3% (31/75) [30.9%, 52.6%] | 41.3% (31/75) [30.9%, 52.6%] | 26.7% (20/75) [18.0%, 37.6%] |
| structural_only | 41.3% (31/75) [30.9%, 52.6%] | 41.3% (31/75) [30.9%, 52.6%] | 26.7% (20/75) [18.0%, 37.6%] |
| semantic_only | 90.7% (68/75) [82.0%, 95.4%] | **88.0% (66/75) [78.7%, 93.6%]** | **86.7% (65/75) [77.2%, 92.6%]** |
| token_overlap (lexical) | **92.0% (69/75) [83.6%, 96.3%]** | 85.3% (64/75) [75.6%, 91.6%] | 76.0% (57/75) [65.2%, 84.2%] |
| random_baseline | 45.7% (343/750) [42.2%, 49.3%] | 44.1% (331/750) [40.6%, 47.7%] | 34.1% (256/750) [30.8%, 37.6%] |

## Top Gaps — Latest Cutoff 2023 (alpha=0.5)

| Rank | Entity A | Entity B | Structural | Semantic | Fused |
|---|---|---|---|---|---|
| 1 | canon_Method_00971<br><small>Paragraph Ranker [Method]</small> | canon_Task_00971<br><small>Ranking Paragraphs [Task]</small> | 0.9944 | 0.9678 | 0.9811 |
| 2 | canon_Method_00382<br><small>forward LSTM [Method]</small> | canon_Method_01299<br><small>backward LSTM [Method]</small> | 0.9700 | 0.9885 | 0.9793 |
| 3 | canon_Method_07565<br><small>lyrics generation system [Method]</small> | canon_Method_07566<br><small>unified structure-aware lyrics generation framework [Method]</small> | 0.9958 | 0.9588 | 0.9773 |
| 4 | canon_Method_04238<br><small>multi-encoder approaches [Method]</small> | canon_Method_04539<br><small>dual-encoder structures [Method]</small> | 0.9884 | 0.9621 | 0.9752 |
| 5 | canon_Method_03072<br><small>reward estimator [Method]</small> | canon_Method_03987<br><small>reward learning [Method]</small> | 0.9885 | 0.9613 | 0.9749 |
| 6 | canon_Method_04955<br><small>All-in-One Speech Translation Toolkit [Method]</small> | canon_Task_02267<br><small>speech-to-speech translation systems [Task]</small> | 0.9761 | 0.9717 | 0.9739 |
| 7 | canon_Method_07740<br><small>NAG-NER [Method]</small> | canon_Method_07744<br><small>NAG [Method]</small> | 0.9823 | 0.9609 | 0.9716 |
| 8 | canon_Method_07711<br><small>sentiment analysis systems [Method]</small> | canon_Other_06392<br><small>sentiment consistency [Other]</small> | 0.9915 | 0.9505 | 0.9710 |
| 9 | canon_Task_01074<br><small>Noun–Noun Compound Interpretation [Task]</small> | canon_Task_01075<br><small>semantic interpretation of noun–noun compounds [Task]</small> | 0.9738 | 0.9633 | 0.9685 |
| 10 | canon_Method_07740<br><small>NAG-NER [Method]</small> | canon_Method_07743<br><small>NAG- [Method]</small> | 0.9650 | 0.9695 | 0.9672 |

## Notes

- **Alpha sweep:** [0.0, 0.25, 0.5, 0.75, 1.0]  
- **Ablations:** structural_only, semantic_only, token_overlap, random_baseline  
- **Top-K evaluated per setting:** 75  
- **Random baseline seeds:** [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]  
- **Bold cells** indicate the best hit rate for that cutoff.  
- **Structural-only** (α=1.0) and **semantic-only** (α=0.0) are included in the alpha sweep.  
- **Random baseline** draws top-75 across seeds 1..10 from the filtered unlinked candidate pool and reports pooled hit rate and 95% Wilson CI.  
- **Token-overlap** ranks the same filtered candidate pool by Jaccard overlap of ≥4-character surface-form tokens (top-75).  

## Input Files

Gap files: `component5/output/gaps/{domain}_{cutoff}_alpha{alpha}.json` (from 04)  
Cutoff views: `preprocessing/output/{domain}_{cutoff}_{train,test}/`  
