# Component 6 — Ablation Results (Lenient): COVID

**Domain:** COVID  
**Cutoffs:** 2020, 2021, 2022  
**Top-K per setting:** 75  
**Canonical source:** `E:\CAP\c2_full_bundle\c2_full_bundle\preprocessing\output`  
**Citation path:** mention-velocity (fallback; empty S2 cache)  
**Velocity window (corrected):** W(c)=[c-2, c], K=3, mean-of-deltas  
**Validation:** Post-cutoff co-mention check (lenient, OLDCODE methodology)  
**Generated:** 2026-12-11T23:18:28  

## Hit Rate by Setting × Cutoff

| Setting | Cutoff 2020 | Cutoff 2021 | Cutoff 2022 |
|---|---|---|---|
| fused_only alpha=0 (C5) | **92.0% (69/75)** | **92.0% (69/75)** | **90.7% (68/75)** |
| fusion control alpha=0.5 (C5) | 52.0% (39/75) | 49.3% (37/75) | 40.0% (30/75) |
| velocity corrected (C6 re-ranked) | 60.0% (45/75) | 84.0% (63/75) | 81.3% (61/75) |
| velocity legacy (2022–2024 endpoint) | — | — | — |
| random_baseline | 23.3% (175/750) | 21.5% (161/750) | 20.5% (154/750) |

## Top Velocity Gaps — Latest Cutoff 2022

| Rank | Entity A | Entity B | Fused | vel_u | vel_v | Priority |
|---|---|---|---|---|---|---|
| 1 | canon_Method_02025<br><small>topic models [Method]</small> | canon_Method_02026<br><small>topic modeling techniques [Method]</small> | 0.9879 | 513.0000 | 513.0000 | 131.8868 |
| 2 | canon_Method_02023<br><small>Topic Modeling Comparison [Method]</small> | canon_Method_02026<br><small>topic modeling techniques [Method]</small> | 0.9868 | 513.0000 | 513.0000 | 131.7347 |
| 3 | canon_Method_02023<br><small>Topic Modeling Comparison [Method]</small> | canon_Method_02025<br><small>topic models [Method]</small> | 0.9821 | 513.0000 | 513.0000 | 131.1170 |
| 4 | canon_Material_00024<br><small>Twitter data [Material]</small> | canon_Material_00165<br><small>Twitter Posts [Material]</small> | 0.9780 | 696.5000 | 1026.0000 | 130.5645 |
| 5 | canon_Other_02197<br><small>humoral immune response [Other]</small> | canon_Other_02357<br><small>humoral and cellular immunity [Other]</small> | 0.9730 | 202.0000 | 176.0000 | 129.8904 |
| 6 | canon_Method_00139<br><small>ensemble model [Method]</small> | canon_Method_01707<br><small>Ensemble Learning ( [Method]</small> | 0.9753 | 181.0000 | 117.0000 | 122.1590 |
| 7 | canon_Method_01480<br><small>topic modeling approaches [Method]</small> | canon_Task_00835<br><small>topic modelling [Task]</small> | 0.9727 | 83.0000 | 162.5000 | 105.2942 |
| 8 | canon_Method_00092<br><small>social media mining [Method]</small> | canon_Method_00344<br><small>social media analytics [Method]</small> | 0.9768 | 140.0000 | 76.5000 | 102.5593 |
| 9 | canon_Method_00023<br><small>deep learning techniques [Method]</small> | canon_Method_01589<br><small>machine learning and deep learning models [Method]</small> | 0.9889 | 266.5000 | 65.0000 | 98.1495 |
| 10 | canon_Task_00794<br><small>Chest X-ray Classification [Task]</small> | canon_Task_00798<br><small>chest X-ray interpretation [Task]</small> | 0.9754 | 61.5000 | 173.5000 | 95.1025 |

## Notes

- **Validation mode:** lenient post-cutoff co-mention (Eq. 18, matching OLDCODE).
- **Random baseline** draws 75 pairs uniformly across seeds [1, 2, 3, 4, 5, 6, 7, 8, 9, 10].
- **Bold cells** indicate the best hit rate for that cutoff.
