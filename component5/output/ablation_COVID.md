# Component 5 — Ablation Results: COVID

**Domain:** COVID  
**Gap source:** `04_fuse_and_rank.py` (FAISS-ranked, top-75 per setting)  
**Validation:** Post-cutoff co-mention check (lenient, OLDCODE methodology)  
**Canonical source:** `E:\CAP\c2_full_bundle\c2_full_bundle\preprocessing\output`  
**Generated:** 2026-12-08 22:40:55  

## Hit Rate by Setting × Cutoff

| Setting | Cutoff 2020 | Cutoff 2021 | Cutoff 2022 |
|---|---|---|---|
| α=0.0 (semantic-only) | **92.0% (69/75)** | **92.0% (69/75)** | **90.7% (68/75)** |
| α=0.25 | 60.0% (45/75) | 53.3% (40/75) | 56.0% (42/75) |
| α=0.5 (default) | 52.0% (39/75) | 49.3% (37/75) | 40.0% (30/75) |
| α=0.75 | 37.3% (28/75) | 37.3% (28/75) | 42.7% (32/75) |
| α=1.0 (structural-only) | 16.0% (12/75) | 16.0% (12/75) | 14.7% (11/75) |
| structural_only | 16.0% (12/75) | 16.0% (12/75) | 14.7% (11/75) |
| semantic_only | **92.0% (69/75)** | **92.0% (69/75)** | **90.7% (68/75)** |
| random_baseline | 32.5% (24.33/75.0) | 33.8% (25.33/75.0) | 35.1% (26.33/75.0) |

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
- **Ablations:** structural_only, semantic_only, random_baseline  
- **Top-K evaluated per setting:** 75  
- **Random baseline seeds:** [42, 123, 456]  
- **Bold cells** indicate the best hit rate for that cutoff.  
- **Structural-only** (α=1.0) and **semantic-only** (α=0.0) are included in the alpha sweep.  
- **Random baseline** shuffles the α=0.5 candidate pairs, truncates to top-75 per seed, and reports mean hit rate over seeds.  

## Input Files

Gap files: `component5/output/gaps/{domain}_{cutoff}_alpha{alpha}.json` (from 04)  
Cutoff views: `preprocessing/output/{domain}_{cutoff}_{train,test}/`  
