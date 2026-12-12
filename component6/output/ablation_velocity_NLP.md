# Component 6 — Ablation Results (Lenient): NLP

**Domain:** NLP  
**Cutoffs:** 2021, 2022, 2023  
**Top-K per setting:** 75  
**Canonical source:** `E:\CAP\c2_full_bundle\c2_full_bundle\preprocessing\output`  
**Citation path:** mention-velocity (fallback; empty S2 cache)  
**Velocity window (corrected):** W(c)=[c-2, c], K=3, mean-of-deltas  
**Validation:** Post-cutoff co-mention check (lenient, OLDCODE methodology)  
**Generated:** 2026-12-11T23:18:23  

## Hit Rate by Setting × Cutoff

| Setting | Cutoff 2021 | Cutoff 2022 | Cutoff 2023 |
|---|---|---|---|
| fused_only alpha=0 (C5) | **90.7% (68/75)** | **88.0% (66/75)** | **86.7% (65/75)** |
| fusion control alpha=0.5 (C5) | 80.0% (60/75) | 72.0% (54/75) | 70.7% (53/75) |
| velocity corrected (C6 re-ranked) | 88.0% (66/75) | 86.7% (65/75) | 77.3% (58/75) |
| velocity legacy (2022–2024 endpoint) | — | — | — |
| random_baseline | 45.7% (343/750) | 44.1% (331/750) | 34.1% (256/750) |

## Top Velocity Gaps — Latest Cutoff 2023

| Rank | Entity A | Entity B | Fused | vel_u | vel_v | Priority |
|---|---|---|---|---|---|---|
| 1 | canon_Method_00299<br><small>ChatGPT [Method]</small> | canon_Method_07759<br><small>ChatGPT-based [Method]</small> | 0.9926 | 122.0000 | 406.5000 | 29.2810 |
| 2 | canon_Method_00228<br><small>summarization model [Method]</small> | canon_Method_01608<br><small>summarization technology [Method]</small> | 0.9893 | 89.5000 | 116.0000 | 29.1854 |
| 3 | canon_Task_00893<br><small>Structured Sentiment Analysis [Task]</small> | canon_Task_03507<br><small>implicit sentiment analysis [Task]</small> | 0.9876 | 25.5000 | 102.0000 | 27.1578 |
| 4 | canon_Method_00570<br><small>annotation scheme [Method]</small> | canon_Method_08046<br><small>annotation framework [Method]</small> | 0.9839 | 47.0000 | 11.5000 | 20.1699 |
| 5 | canon_Method_06555<br><small>parameter-efficient fine-tuning strategy [Method]</small> | canon_Method_08139<br><small>fine-tuning framework [Method]</small> | 0.9856 | 29.5000 | 7.5000 | 18.2331 |
| 6 | canon_Method_01699<br><small>two-stage framework [Method]</small> | canon_Method_07510<br><small>Three-Stage Approach [Method]</small> | 0.9897 | 22.0000 | 14.0000 | 17.8145 |
| 7 | canon_Method_00194<br><small>data augmentation techniques [Method]</small> | canon_Method_01361<br><small>data augmentation approach [Method]</small> | 0.9928 | 19.5000 | 14.0000 | 16.6290 |
| 8 | canon_Method_01390<br><small>Semi-Autoregressive [Method]</small> | canon_Method_08002<br><small>non-autoregressive approach [Method]</small> | 0.9907 | 126.5000 | 4.0000 | 16.5944 |
| 9 | canon_Material_00246<br><small>literary novels [Material]</small> | canon_Material_02634<br><small>literary works [Material]</small> | 0.9864 | 25.5000 | 7.0000 | 16.0287 |
| 10 | canon_Task_00186<br><small>NLI) [Task]</small> | canon_Task_00766<br><small>NLU) [Task]</small> | 0.9833 | 34.0000 | 3.0000 | 15.9783 |

## Notes

- **Validation mode:** lenient post-cutoff co-mention (Eq. 18, matching OLDCODE).
- **Random baseline** draws 75 pairs uniformly across seeds [1, 2, 3, 4, 5, 6, 7, 8, 9, 10].
- **Bold cells** indicate the best hit rate for that cutoff.
