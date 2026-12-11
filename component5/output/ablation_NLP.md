# Component 5 — Ablation Results: NLP

**Domain:** NLP  
**Gap source:** `04_fuse_and_rank.py` (FAISS-ranked, top-75 per setting)  
**Validation:** Post-cutoff co-mention check (lenient, OLDCODE methodology)  
**Canonical source:** `E:\CAP\c2_full_bundle\c2_full_bundle\preprocessing\output`  
**Generated:** 2026-12-08 22:40:50  

## Hit Rate by Setting × Cutoff

| Setting | Cutoff 2021 | Cutoff 2022 | Cutoff 2023 |
|---|---|---|---|
| α=0.0 (semantic-only) | **90.7% (68/75)** | **88.0% (66/75)** | **86.7% (65/75)** |
| α=0.25 | 80.0% (60/75) | 72.0% (54/75) | 68.0% (51/75) |
| α=0.5 (default) | 80.0% (60/75) | 72.0% (54/75) | 70.7% (53/75) |
| α=0.75 | 70.7% (53/75) | 64.0% (48/75) | 57.3% (43/75) |
| α=1.0 (structural-only) | 41.3% (31/75) | 41.3% (31/75) | 26.7% (20/75) |
| structural_only | 41.3% (31/75) | 41.3% (31/75) | 26.7% (20/75) |
| semantic_only | **90.7% (68/75)** | **88.0% (66/75)** | **86.7% (65/75)** |
| random_baseline | 76.4% (57.33/75.0) | 72.9% (54.67/75.0) | 60.9% (45.67/75.0) |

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
- **Ablations:** structural_only, semantic_only, random_baseline  
- **Top-K evaluated per setting:** 75  
- **Random baseline seeds:** [42, 123, 456]  
- **Bold cells** indicate the best hit rate for that cutoff.  
- **Structural-only** (α=1.0) and **semantic-only** (α=0.0) are included in the alpha sweep.  
- **Random baseline** shuffles the α=0.5 candidate pairs, truncates to top-75 per seed, and reports mean hit rate over seeds.  

## Input Files

Gap files: `component5/output/gaps/{domain}_{cutoff}_alpha{alpha}.json` (from 04)  
Cutoff views: `preprocessing/output/{domain}_{cutoff}_{train,test}/`  
