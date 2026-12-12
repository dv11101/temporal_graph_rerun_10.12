# Component 5 — Validation statistics (lenient co-mention)

**Generated:** 2026-12-11T23:18:10  
**Top-K per setting:** 75  
**Seeds:** [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]  
**Canonical source:** `E:\CAP\c2_full_bundle\c2_full_bundle\preprocessing\output`  

Validation uses post-cutoff token co-mention (lenient, matching OLDCODE/component5/05_evaluate.py).

---

## NLP — cutoff 2021

| Setting | Pool | Hit Rate (Lenient) | 95% Wilson CI | Hits / Scored |
|---|---|---:|---:|---:|
| 0.0 | `NLP_2021_alpha0.json` | 90.7% | [82.0%, 95.4%] | 68/75 |
| 0.25 | `NLP_2021_alpha0.25.json` | 80.0% | [69.6%, 87.5%] | 60/75 |
| 0.5 | `NLP_2021_alpha0.5.json` | 80.0% | [69.6%, 87.5%] | 60/75 |
| 0.75 | `NLP_2021_alpha0.75.json` | 70.7% | [59.6%, 79.8%] | 53/75 |
| 1.0 | `NLP_2021_alpha1.json` | 41.3% | [30.9%, 52.6%] | 31/75 |
| structural_only | `NLP_2021_alpha1.json` | 41.3% | [30.9%, 52.6%] | 31/75 |
| semantic_only | `NLP_2021_alpha0.json` | 90.7% | [82.0%, 95.4%] | 68/75 |
| token_overlap | `NLP_2021_candidates.json` | **92.0%** | [83.6%, 96.3%] | 69/75 |
| random_baseline | `NLP_2021_candidates.json` | 45.7% | [42.2%, 49.3%] | 343/750 |

- `mcnemar_sem_vs_token`: n_shared=1, b=0, c=0, p=1.0
- `mcnemar_sem_vs_alpha05`: n_shared=1, b=0, c=0, p=1.0

---

## NLP — cutoff 2022

| Setting | Pool | Hit Rate (Lenient) | 95% Wilson CI | Hits / Scored |
|---|---|---:|---:|---:|
| 0.0 | `NLP_2022_alpha0.json` | **88.0%** | [78.7%, 93.6%] | 66/75 |
| 0.25 | `NLP_2022_alpha0.25.json` | 72.0% | [61.0%, 80.9%] | 54/75 |
| 0.5 | `NLP_2022_alpha0.5.json` | 72.0% | [61.0%, 80.9%] | 54/75 |
| 0.75 | `NLP_2022_alpha0.75.json` | 64.0% | [52.7%, 73.9%] | 48/75 |
| 1.0 | `NLP_2022_alpha1.json` | 41.3% | [30.9%, 52.6%] | 31/75 |
| structural_only | `NLP_2022_alpha1.json` | 41.3% | [30.9%, 52.6%] | 31/75 |
| semantic_only | `NLP_2022_alpha0.json` | **88.0%** | [78.7%, 93.6%] | 66/75 |
| token_overlap | `NLP_2022_candidates.json` | 85.3% | [75.6%, 91.6%] | 64/75 |
| random_baseline | `NLP_2022_candidates.json` | 44.1% | [40.6%, 47.7%] | 331/750 |

- `mcnemar_sem_vs_token`: n_shared=0, b=0, c=0, p=1.0
- `mcnemar_sem_vs_alpha05`: n_shared=0, b=0, c=0, p=1.0

---

## NLP — cutoff 2023

| Setting | Pool | Hit Rate (Lenient) | 95% Wilson CI | Hits / Scored |
|---|---|---:|---:|---:|
| 0.0 | `NLP_2023_alpha0.json` | **86.7%** | [77.2%, 92.6%] | 65/75 |
| 0.25 | `NLP_2023_alpha0.25.json` | 68.0% | [56.8%, 77.5%] | 51/75 |
| 0.5 | `NLP_2023_alpha0.5.json` | 70.7% | [59.6%, 79.8%] | 53/75 |
| 0.75 | `NLP_2023_alpha0.75.json` | 57.3% | [46.1%, 67.9%] | 43/75 |
| 1.0 | `NLP_2023_alpha1.json` | 26.7% | [18.0%, 37.6%] | 20/75 |
| structural_only | `NLP_2023_alpha1.json` | 26.7% | [18.0%, 37.6%] | 20/75 |
| semantic_only | `NLP_2023_alpha0.json` | **86.7%** | [77.2%, 92.6%] | 65/75 |
| token_overlap | `NLP_2023_candidates.json` | 76.0% | [65.2%, 84.2%] | 57/75 |
| random_baseline | `NLP_2023_candidates.json` | 34.1% | [30.8%, 37.6%] | 256/750 |

- `mcnemar_sem_vs_token`: n_shared=0, b=0, c=0, p=1.0
- `mcnemar_sem_vs_alpha05`: n_shared=0, b=0, c=0, p=1.0

---

## COVID — cutoff 2020

| Setting | Pool | Hit Rate (Lenient) | 95% Wilson CI | Hits / Scored |
|---|---|---:|---:|---:|
| 0.0 | `COVID_2020_alpha0.json` | 92.0% | [83.6%, 96.3%] | 69/75 |
| 0.25 | `COVID_2020_alpha0.25.json` | 60.0% | [48.7%, 70.3%] | 45/75 |
| 0.5 | `COVID_2020_alpha0.5.json` | 52.0% | [40.9%, 62.9%] | 39/75 |
| 0.75 | `COVID_2020_alpha0.75.json` | 37.3% | [27.3%, 48.6%] | 28/75 |
| 1.0 | `COVID_2020_alpha1.json` | 16.0% | [9.4%, 25.9%] | 12/75 |
| structural_only | `COVID_2020_alpha1.json` | 16.0% | [9.4%, 25.9%] | 12/75 |
| semantic_only | `COVID_2020_alpha0.json` | 92.0% | [83.6%, 96.3%] | 69/75 |
| token_overlap | `COVID_2020_candidates.json` | **93.3%** | [85.3%, 97.1%] | 70/75 |
| random_baseline | `COVID_2020_candidates.json` | 23.3% | [20.4%, 26.5%] | 175/750 |

- `mcnemar_sem_vs_token`: n_shared=6, b=0, c=0, p=1.0
- `mcnemar_sem_vs_alpha05`: n_shared=8, b=0, c=0, p=1.0

---

## COVID — cutoff 2021

| Setting | Pool | Hit Rate (Lenient) | 95% Wilson CI | Hits / Scored |
|---|---|---:|---:|---:|
| 0.0 | `COVID_2021_alpha0.json` | **92.0%** | [83.6%, 96.3%] | 69/75 |
| 0.25 | `COVID_2021_alpha0.25.json` | 53.3% | [42.2%, 64.2%] | 40/75 |
| 0.5 | `COVID_2021_alpha0.5.json` | 49.3% | [38.3%, 60.4%] | 37/75 |
| 0.75 | `COVID_2021_alpha0.75.json` | 37.3% | [27.3%, 48.6%] | 28/75 |
| 1.0 | `COVID_2021_alpha1.json` | 16.0% | [9.4%, 25.9%] | 12/75 |
| structural_only | `COVID_2021_alpha1.json` | 16.0% | [9.4%, 25.9%] | 12/75 |
| semantic_only | `COVID_2021_alpha0.json` | **92.0%** | [83.6%, 96.3%] | 69/75 |
| token_overlap | `COVID_2021_candidates.json` | 86.7% | [77.2%, 92.6%] | 65/75 |
| random_baseline | `COVID_2021_candidates.json` | 21.5% | [18.7%, 24.6%] | 161/750 |

- `mcnemar_sem_vs_token`: n_shared=1, b=0, c=0, p=1.0
- `mcnemar_sem_vs_alpha05`: n_shared=1, b=0, c=0, p=1.0

---

## COVID — cutoff 2022

| Setting | Pool | Hit Rate (Lenient) | 95% Wilson CI | Hits / Scored |
|---|---|---:|---:|---:|
| 0.0 | `COVID_2022_alpha0.json` | **90.7%** | [82.0%, 95.4%] | 68/75 |
| 0.25 | `COVID_2022_alpha0.25.json` | 56.0% | [44.8%, 66.7%] | 42/75 |
| 0.5 | `COVID_2022_alpha0.5.json` | 40.0% | [29.7%, 51.3%] | 30/75 |
| 0.75 | `COVID_2022_alpha0.75.json` | 42.7% | [32.1%, 53.9%] | 32/75 |
| 1.0 | `COVID_2022_alpha1.json` | 14.7% | [8.4%, 24.4%] | 11/75 |
| structural_only | `COVID_2022_alpha1.json` | 14.7% | [8.4%, 24.4%] | 11/75 |
| semantic_only | `COVID_2022_alpha0.json` | **90.7%** | [82.0%, 95.4%] | 68/75 |
| token_overlap | `COVID_2022_candidates.json` | 86.7% | [77.2%, 92.6%] | 65/75 |
| random_baseline | `COVID_2022_candidates.json` | 20.5% | [17.8%, 23.6%] | 154/750 |

- `mcnemar_sem_vs_token`: n_shared=2, b=0, c=0, p=1.0
- `mcnemar_sem_vs_alpha05`: n_shared=1, b=0, c=0, p=1.0
