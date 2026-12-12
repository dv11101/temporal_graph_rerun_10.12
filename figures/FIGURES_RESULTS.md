# Figures 3–8 — Pipeline Evaluation Results

Generated from the active 2,800 NLP / 1,200 COVID-19 pipeline artifacts using [build_figures.py](build_figures.py). All validation metrics use cutoff-local canonicalization and graphs with **post-cutoff token co-mention hits** (top-75 pairs per deterministic ranker, 10-seed pooled random draws = 750/cutoff from each cutoff's filtered unlinked candidate pool). Exact plotted values and 95% Wilson CIs are stored in [figure_data.json](figure_data.json).

## Figure 3 — Extraction Backbones (SciBERT, RoBERTa, PubMedBERT)

| Backbone | Entity F1 (n=551) | Relation F1 (n=3,248) | Typed NLP (%) | Typed COVID (%) |
|---|---:|---:|---:|---:|
| SciBERT | 0.6001 (P=0.5936, R=0.6067) | 0.6757 (P=0.6630, R=0.6889) | 62.9% (49,563 rels) | 39.9% (14,295 rels) |
| RoBERTa | 0.5913 (P=0.5649, R=0.6203) | 0.6653 (P=0.6544, R=0.6766) | 66.3% (76,174 rels) | 45.6% (26,112 rels) |
| PubMedBERT | 0.6007 (P=0.5727, R=0.6316) | 0.6603 (P=0.6870, R=0.6355) | 59.7% (56,841 rels) | 34.7% (20,519 rels) |

## Figure 4 — Cumulative Graph Growth (Cutoff-Local)

| Domain | Source graph | Year | Active Nodes | Cumulative Edges |
|---|---|---:|---:|---:|
| NLP | NLP_2023 | 2018 | 3,507 | 6,329 |
| NLP | NLP_2023 | 2019 | 6,412 | 13,003 |
| NLP | NLP_2023 | 2020 | 9,267 | 19,891 |
| NLP | NLP_2023 | 2021 | 12,015 | 26,893 |
| NLP | NLP_2023 | 2022 | 14,785 | 33,953 |
| NLP | NLP_2023 | 2023 | 17,579 | 41,508 |
| COVID | COVID_2022 | 2019 | 1,353 | 1,889 |
| COVID | COVID_2022 | 2020 | 2,284 | 3,730 |
| COVID | COVID_2022 | 2021 | 3,211 | 5,729 |
| COVID | COVID_2022 | 2022 | 4,235 | 8,473 |

## Figure 5 — Co-Mention Hit Rate at α=0.5 vs Ablation Baselines

**NLP**

| Setting | Cutoff 2021 | Cutoff 2022 | Cutoff 2023 |
|---|---|---|---|
| Semantic-only (α=0) | 90.7% (68/75) | **88.0% (66/75)** | **86.7% (65/75)** |
| Fused α=0.5 | 80.0% (60/75) | 72.0% (54/75) | 70.7% (53/75) |
| Token-overlap (lexical) | **92.0% (69/75)** | 85.3% (64/75) | 76.0% (57/75) |
| Structural-only (α=1) | 41.3% (31/75) | 41.3% (31/75) | 26.7% (20/75) |
| Random baseline (10 seeds) | 45.7% (343/750) | 44.1% (331/750) | 34.1% (256/750) |

**COVID-19**

| Setting | Cutoff 2020 | Cutoff 2021 | Cutoff 2022 |
|---|---|---|---|
| Semantic-only (α=0) | 92.0% (69/75) | **92.0% (69/75)** | **90.7% (68/75)** |
| Fused α=0.5 | 52.0% (39/75) | 49.3% (37/75) | 40.0% (30/75) |
| Token-overlap (lexical) | **93.3% (70/75)** | 86.7% (65/75) | 86.7% (65/75) |
| Structural-only (α=1) | 16.0% (12/75) | 16.0% (12/75) | 14.7% (11/75) |
| Random baseline (10 seeds) | 23.3% (175/750) | 21.5% (161/750) | 20.5% (154/750) |

## Figure 6 — Velocity Re-Ranking vs Fused Ranking

**NLP**

| Setting | Cutoff 2021 | Cutoff 2022 | Cutoff 2023 |
|---|---|---|---|
| Fused α=0 | **90.7% (68/75)** | **88.0% (66/75)** | **86.7% (65/75)** |
| Fused α=0.5 | 80.0% (60/75) | 72.0% (54/75) | 70.7% (53/75) |
| Velocity re-ranked | 88.0% (66/75) | 86.7% (65/75) | 77.3% (58/75) |
| Random baseline (10 seeds) | 45.7% (343/750) | 44.1% (331/750) | 34.1% (256/750) |

**COVID-19**

| Setting | Cutoff 2020 | Cutoff 2021 | Cutoff 2022 |
|---|---|---|---|
| Fused α=0 | **92.0% (69/75)** | **92.0% (69/75)** | **90.7% (68/75)** |
| Fused α=0.5 | 52.0% (39/75) | 49.3% (37/75) | 40.0% (30/75) |
| Velocity re-ranked | 60.0% (45/75) | 84.0% (63/75) | 81.3% (61/75) |
| Random baseline (10 seeds) | 23.3% (175/750) | 21.5% (161/750) | 20.5% (154/750) |

## Figures 7 & 8 — Fusion-Weight Ablation

| Domain | Pooled Random (10 seeds/cutoff) | Cutoffs ($\alpha \in \{0.0, 0.25, 0.5, 0.75, 1.0\}$) |
|---|---:|---|
| NLP | 41.33% | 2021: [90.7, 80.0, 80.0, 70.7, 41.3]; 2022: [88.0, 72.0, 72.0, 64.0, 41.3]; 2023: [86.7, 68.0, 70.7, 57.3, 26.7] |
| COVID | 21.78% | 2020: [92.0, 60.0, 52.0, 37.3, 16.0]; 2021: [92.0, 53.3, 49.3, 37.3, 16.0]; 2022: [90.7, 56.0, 40.0, 42.7, 14.7] |
