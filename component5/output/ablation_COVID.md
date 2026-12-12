# Component 5 — Ablation Results: COVID

**Domain:** COVID  
**Gap source:** `04_fuse_and_rank.py` (FAISS-ranked, top-75 per setting)  
**Validation:** Post-cutoff co-mention check (lenient, OLDCODE methodology)  
**Canonical source:** `E:\CAP\c2_full_bundle\c2_full_bundle\preprocessing\output`  
**Generated:** 2026-12-11 23:17:51  

## Hit Rate by Setting × Cutoff

| Setting | Cutoff 2020 | Cutoff 2021 | Cutoff 2022 |
|---|---|---|---|
| α=0.0 (semantic-only) | 92.0% (69/75) [83.6%, 96.3%] | **92.0% (69/75) [83.6%, 96.3%]** | **90.7% (68/75) [82.0%, 95.4%]** |
| α=0.25 | 60.0% (45/75) [48.7%, 70.3%] | 53.3% (40/75) [42.2%, 64.2%] | 56.0% (42/75) [44.8%, 66.7%] |
| α=0.5 (default) | 52.0% (39/75) [40.9%, 62.9%] | 49.3% (37/75) [38.3%, 60.4%] | 40.0% (30/75) [29.7%, 51.3%] |
| α=0.75 | 37.3% (28/75) [27.3%, 48.6%] | 37.3% (28/75) [27.3%, 48.6%] | 42.7% (32/75) [32.1%, 53.9%] |
| α=1.0 (structural-only) | 16.0% (12/75) [9.4%, 25.9%] | 16.0% (12/75) [9.4%, 25.9%] | 14.7% (11/75) [8.4%, 24.4%] |
| structural_only | 16.0% (12/75) [9.4%, 25.9%] | 16.0% (12/75) [9.4%, 25.9%] | 14.7% (11/75) [8.4%, 24.4%] |
| semantic_only | 92.0% (69/75) [83.6%, 96.3%] | **92.0% (69/75) [83.6%, 96.3%]** | **90.7% (68/75) [82.0%, 95.4%]** |
| token_overlap (lexical) | **93.3% (70/75) [85.3%, 97.1%]** | 86.7% (65/75) [77.2%, 92.6%] | 86.7% (65/75) [77.2%, 92.6%] |
| random_baseline | 23.3% (175/750) [20.4%, 26.5%] | 21.5% (161/750) [18.7%, 24.6%] | 20.5% (154/750) [17.8%, 23.6%] |

## Top Gaps — Latest Cutoff 2022 (alpha=0.5)

| Rank | Entity A | Entity B | Structural | Semantic | Fused |
|---|---|---|---|---|---|
| 1 | canon_Other_00422<br><small>socioeconomic determinants [Other]</small> | canon_Other_01720<br><small>socioeconomic characteristics [Other]</small> | 0.9992 | 0.9821 | 0.9906 |
| 2 | canon_Method_00695<br><small>High-throughput electronic phenotyping algorithms [Method]</small> | canon_Method_00697<br><small>high-throughput phenotyping method [Method]</small> | 0.9978 | 0.9811 | 0.9894 |
| 3 | canon_Other_00667<br><small>side-output information [Other]</small> | canon_Other_00670<br><small>side-output features [Other]</small> | 0.9909 | 0.9602 | 0.9755 |
| 4 | canon_Other_01029<br><small>ExoN domain [Other]</small> | canon_Other_01030<br><small>ExoN functionality [Other]</small> | 0.9959 | 0.9500 | 0.9730 |
| 5 | canon_Material_00071<br><small>EHRs [Material]</small> | canon_Task_00612<br><small>EHR-derived studies [Task]</small> | 0.9901 | 0.9533 | 0.9717 |
| 6 | canon_Other_01451<br><small>D-dimer product [Other]</small> | canon_Other_01453<br><small>D-dimer units [Other]</small> | 0.9739 | 0.9675 | 0.9707 |
| 7 | canon_Metric_00082<br><small>determination coefficient [Metric]</small> | canon_Metric_00104<br><small>explained variance [Metric]</small> | 0.9964 | 0.9402 | 0.9683 |
| 8 | canon_Method_00758<br><small>Phylodynamic models [Method]</small> | canon_Method_00763<br><small>phylodynamic analyses [Method]</small> | 0.9455 | 0.9901 | 0.9678 |
| 9 | canon_Other_00297<br><small>wearable [Other]</small> | canon_Other_00769<br><small>smart devices [Other]</small> | 0.9923 | 0.9415 | 0.9669 |
| 10 | canon_Other_01660<br><small>Battery Exhaustion [Other]</small> | canon_Other_01661<br><small>battery discharge [Other]</small> | 0.9776 | 0.9559 | 0.9667 |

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
