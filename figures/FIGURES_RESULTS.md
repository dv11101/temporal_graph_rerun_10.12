# Figures 3–8 — Pipeline Evaluation Results

Generated from the active 2,800 NLP / 1,200 COVID-19 pipeline artifacts using [build_figures.py](build_figures.py). Everything uses cutoff-local canonicalization and graphs, and **strict post-cutoff co-extraction hits** (both canonical IDs extracted from one post-cutoff paper). Exact plotted values are stored in [figure_data.json](figure_data.json).

| Figure | Source artifact(s) |
|---|---|
| 3 — extraction backbones | `component2/component2_entity_relation_extraction/reports/COMPONENT2_MODEL_COMPARISON.md` |
| 4 — graph growth | `component4/graph_summary.json` → `graphs.NLP_2023.cumulative_by_year`, `graphs.COVID_2022.cumulative_by_year` |
| 5 — hit rate @ α=0.5 | `component5/output/ablation_{NLP,COVID}.json` and `component5/output/statistics.json` |
| 6 — velocity re-ranking | `component6/output/ablation_velocity_{NLP,COVID}.json`; `component6/output/citations/{NLP,COVID}_citation_coverage.json` |
| 7 — α heatmap | `component5/output/ablation_{NLP,COVID}.json` |
| 8 — α curves | `component5/output/ablation_{NLP,COVID}.json` |

## Figure 3 — Extraction Backbones (SciBERT, RoBERTa, PubMedBERT)

SciERC test evaluation (551 sentences for Entity F1; 3,248 pairs for Relation F1) and non-generic typed-relation share on the active 2,800 NLP / 1,200 COVID-19 corpora:

| Backbone | Entity F1 | Relation F1 | Typed NLP (%) | Typed COVID (%) |
|---|---:|---:|---:|---:|
| SciBERT | 0.6001 (P=0.5936, R=0.6067) | 0.6757 (P=0.6630, R=0.6889) | 62.9% (49,563 rels) | 39.9% (14,295 rels) |
| RoBERTa | 0.5913 (P=0.5649, R=0.6203) | 0.6653 (P=0.6544, R=0.6766) | 66.3% (76,174 rels) | 45.6% (26,112 rels) |
| PubMedBERT | 0.6007 (P=0.5727, R=0.6316) | 0.6603 (P=0.6870, R=0.6355) | 59.7% (56,841 rels) | 34.7% (20,519 rels) |

## Figure 4 — Cumulative graph growth (cutoff-local, leakage-free)

| Domain | Source graph | Year | Nodes | Edges |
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

These replace the old whole-corpus 2018–2024 series. The deepest cutoff-local graph per domain is used (NLP 2023 covers 2018–2023, COVID 2022 covers 2019–2022).

## Figure 5 — Strict hit rate at α=0.5 vs random and co-occurrence

Cells: **strict% (strict hits / n)**. Random n=750 pooled over ≥10 seeds; co-occurrence pools are small (n=4–8 NLP, 19–29 COVID), so its rates are unstable.

**NLP**

| Setting | Cutoff 2021 | Cutoff 2022 | Cutoff 2023 |
|---|---|---|---|
| Fused α=0.5 | 0.0% (0/75) | 0.0% (0/75) | 0.0% (0/75) |
| Random (own pool) | 0.0% (0/750) | 0.0% (0/750) | 0.0% (0/750) |
| Co-occurrence | 0.0% (0/6) | 0.0% (0/4) | 0.0% (0/8) |

**COVID**

| Setting | Cutoff 2020 | Cutoff 2021 | Cutoff 2022 |
|---|---|---|---|
| Fused α=0.5 | 2.7% (2/75) | 0.0% (0/75) | 0.0% (0/75) |
| Random (own pool) | 0.0% (0/750) | 0.0% (0/750) | 0.1% (1/750) |
| Co-occurrence | 10.5% (2/19) | 0.0% (0/29) | 0.0% (0/23) |

## Figure 6 — Strict velocity re-ranking (current, citation-weighted)

Cells: **strict% (strict hits / n)**. Corrected = rolling cutoff-local W(c)=[c−2,c], K=3, P95-clamped priority; legacy = fixed 2022–2024 endpoint (leaky). Citation coverage: NLP 1,806/2,800 = 64.5%; COVID 931/1,194 = 78.0% (`component6/output/citations/*_citation_coverage.json`). Paired McNemar, corrected vs fused α=0: p = 1.0 in both domains.

**NLP**

| Setting | Cutoff 2021 | Cutoff 2022 | Cutoff 2023 |
|---|---|---|---|
| Fused α=0 (headline) | 2.7% (2/75) | 0.0% (0/75) | 0.0% (0/75) |
| Fused α=0.5 (control) | 0.0% (0/75) | 0.0% (0/75) | 0.0% (0/75) |
| Velocity corrected | 5.3% (4/75) | 1.3% (1/75) | 0.0% (0/75) |
| Velocity legacy | 1.3% (1/75) | 1.3% (1/75) | 0.0% (0/75) |
| Random (own pool) | 0.0% (0/750) | 0.0% (0/750) | 0.0% (0/750) |

**COVID**

| Setting | Cutoff 2020 | Cutoff 2021 | Cutoff 2022 |
|---|---|---|---|
| Fused α=0 (headline) | 13.3% (10/75) | 13.3% (10/75) | 14.7% (11/75) |
| Fused α=0.5 (control) | 2.7% (2/75) | 0.0% (0/75) | 0.0% (0/75) |
| Velocity corrected | 12.0% (9/75) | 9.3% (7/75) | 4.0% (3/75) |
| Velocity legacy | 6.7% (5/75) | 5.3% (4/75) | 5.3% (4/75) |
| Random (own pool) | 0.0% (0/750) | 0.0% (0/750) | 0.1% (1/750) |

## Figure 7 — Strict fusion-weight ablation heatmap

Cells: **strict% (strict hits / n)**, top-75 per setting.

**NLP**

| α | Cutoff 2021 | Cutoff 2022 | Cutoff 2023 |
|---|---|---|---|
| 0.0 | 2.7% (2/75) | 0.0% (0/75) | 0.0% (0/75) |
| 0.25 | 0.0% (0/75) | 0.0% (0/75) | 0.0% (0/75) |
| 0.5 | 0.0% (0/75) | 0.0% (0/75) | 0.0% (0/75) |
| 0.75 | 0.0% (0/75) | 0.0% (0/75) | 0.0% (0/75) |
| 1.0 | 0.0% (0/75) | 0.0% (0/75) | 0.0% (0/75) |

**COVID**

| α | Cutoff 2020 | Cutoff 2021 | Cutoff 2022 |
|---|---|---|---|
| 0.0 | 13.3% (10/75) | 13.3% (10/75) | 14.7% (11/75) |
| 0.25 | 4.0% (3/75) | 1.3% (1/75) | 0.0% (0/75) |
| 0.5 | 2.7% (2/75) | 0.0% (0/75) | 0.0% (0/75) |
| 0.75 | 2.7% (2/75) | 2.7% (2/75) | 0.0% (0/75) |
| 1.0 | 0.0% (0/75) | 0.0% (0/75) | 0.0% (0/75) |

## Figure 8 — Strict hit rate vs α

α=0 = SPECTER semantic-only (headline), α=1 = Node2Vec structural-only. Dashed line = own-pool random baseline pooled over the domain's three cutoffs.

| Domain | Metric | Random baseline (pooled) | Cutoffs |
|---|---|---:|---|
| NLP | strict | 0.00% | 2021: [2.7, 0.0, 0.0, 0.0, 0.0], 2022: [0.0, 0.0, 0.0, 0.0, 0.0], 2023: [0.0, 0.0, 0.0, 0.0, 0.0] |
| COVID | strict | 0.04% | 2020: [13.3, 4.0, 2.7, 2.7, 0.0], 2021: [13.3, 1.3, 0.0, 2.7, 0.0], 2022: [14.7, 0.0, 0.0, 0.0, 0.0] |

## Reproduce

```bash
python figures/build_figures.py
```

Outputs: `fig3_*.png` … `fig8_*.png`, `figures_3_8.pdf`, `figure_data.json` in `figures/`.
