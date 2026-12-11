# Component 3 — Retrospective Validation: NLP (ACL/arXiv)

**Cutoff year:** 2021  
**Post-cutoff window:** 2022–2024  
**Data source:** `cutoff_local_views` (leakage-free)  
**Scoring:** `cooccurrence`  
**Validation:** Post-cutoff co-mention check (lenient, Eq. 18)  

## Dataset

| Metric | Value |
|---|---:|
| Entities considered (cutoff train) | 14,254 |
| Relations considered (cutoff train) | 14,635 |
| Papers total | 2,800 |
| Papers pre-cutoff (≤2021) | 1,600 |
| Papers post-cutoff (>2021) | 1,200 |

## Results

| Metric | Value |
|---|---:|
| Candidate gaps scored | 75 |
| Hits (materialized, lenient) | 42 |
| Misses (not materialized) | 33 |
| **Hit rate** | **56.00%** |
| Wall-clock time | 0.77 s |

Note: title + abstract (cutoff views omit abstracts when unavailable).

## Top materialized gaps (post-cutoff co-mentions)

1. **model** ⟷ **framework** (`canon_Metric_00022` / `canon_Other_00012`) · score=24.0000
   - Pre-cutoff co-occurrences: 24
   - First seen: 2018

2. **model** ⟷ **question answering** (`canon_Metric_00022` / `canon_Task_00005`) · score=21.0000
   - Pre-cutoff co-occurrences: 21
   - First seen: 2018

3. **neural networks** ⟷ **model** (`canon_Method_00005` / `canon_Metric_00022`) · score=20.0000
   - Pre-cutoff co-occurrences: 20
   - First seen: 2018

4. **sequence-to-sequence model** ⟷ **model** (`canon_Method_00031` / `canon_Metric_00022`) · score=20.0000
   - Pre-cutoff co-occurrences: 20
   - First seen: 2018

5. **model** ⟷ **Neural Machine Translation** (`canon_Metric_00022` / `canon_Task_00001`) · score=20.0000
   - Pre-cutoff co-occurrences: 20
   - First seen: 2018

6. **neural networks** ⟷ **models** (`canon_Method_00005` / `canon_Other_00002`) · score=19.0000
   - Pre-cutoff co-occurrences: 19
   - First seen: 2018

7. **pre-trained language models** ⟷ **model** (`canon_Method_00007` / `canon_Metric_00022`) · score=17.0000
   - Pre-cutoff co-occurrences: 17
   - First seen: 2018

8. **methods** ⟷ **framework** (`canon_Other_00006` / `canon_Other_00012`) · score=17.0000
   - Pre-cutoff co-occurrences: 17
   - First seen: 2018

9. **approach** ⟷ **representations** (`canon_Other_00004` / `canon_Other_00017`) · score=16.0000
   - Pre-cutoff co-occurrences: 16
   - First seen: 2018

10. **models** ⟷ **Neural Machine Translation** (`canon_Other_00002` / `canon_Task_00001`) · score=15.0000
   - Pre-cutoff co-occurrences: 15
   - First seen: 2018

## Top missed gaps (not materialized post-cutoff)

1. **approach** ⟷ **tasks** (`canon_Other_00004` / `canon_Other_00010`) · score=25.0000
   - Pre-cutoff co-occurrences: 25
   - First seen: 2018

2. **it** ⟷ **framework** (`canon_Other_00005` / `canon_Other_00012`) · score=19.0000
   - Pre-cutoff co-occurrences: 19
   - First seen: 2018

3. **approach** ⟷ **framework** (`canon_Other_00004` / `canon_Other_00012`) · score=17.0000
   - Pre-cutoff co-occurrences: 17
   - First seen: 2018

4. **task** ⟷ **baseline** (`canon_Metric_00150` / `canon_Other_00011`) · score=15.0000
   - Pre-cutoff co-occurrences: 15
   - First seen: 2018

5. **methods** ⟷ **approaches** (`canon_Other_00006` / `canon_Other_00009`) · score=15.0000
   - Pre-cutoff co-occurrences: 15
   - First seen: 2018

6. **low** ⟷ **approach** (`canon_Metric_00279` / `canon_Other_00004`) · score=14.0000
   - Pre-cutoff co-occurrences: 14
   - First seen: 2018

7. **method** ⟷ **they** (`canon_Other_00003` / `canon_Other_00015`) · score=14.0000
   - Pre-cutoff co-occurrences: 14
   - First seen: 2018

8. **NLP** ⟷ **models** (`canon_Material_00309` / `canon_Other_00002`) · score=13.0000
   - Pre-cutoff co-occurrences: 13
   - First seen: 2018

9. **model** ⟷ **architecture** (`canon_Metric_00022` / `canon_Other_00022`) · score=13.0000
   - Pre-cutoff co-occurrences: 13
   - First seen: 2018

10. **BERT** ⟷ **it** (`canon_Material_00786` / `canon_Other_00005`) · score=13.0000
   - Pre-cutoff co-occurrences: 13
   - First seen: 2019
