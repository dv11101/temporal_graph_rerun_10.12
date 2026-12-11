# Component 3 — Retrospective Validation: NLP (ACL/arXiv)

**Cutoff year:** 2023  
**Post-cutoff window:** 2024–2024  
**Data source:** `cutoff_local_views` (leakage-free)  
**Scoring:** `cooccurrence`  
**Validation:** Post-cutoff co-mention check (lenient, Eq. 18)  

## Dataset

| Metric | Value |
|---|---:|
| Entities considered (cutoff train) | 20,864 |
| Relations considered (cutoff train) | 22,616 |
| Papers total | 2,800 |
| Papers pre-cutoff (≤2023) | 2,400 |
| Papers post-cutoff (>2023) | 400 |

## Results

| Metric | Value |
|---|---:|
| Candidate gaps scored | 75 |
| Hits (materialized, lenient) | 41 |
| Misses (not materialized) | 34 |
| **Hit rate** | **54.67%** |
| Wall-clock time | 0.96 s |

Note: title + abstract (cutoff views omit abstracts when unavailable).

## Top materialized gaps (post-cutoff co-mentions)

1. **model** ⟷ **framework** (`canon_Metric_00026` / `canon_Other_00011`) · score=41.0000
   - Pre-cutoff co-occurrences: 41
   - First seen: 2018

2. **pre-trained language models** ⟷ **model** (`canon_Method_00004` / `canon_Metric_00026`) · score=29.0000
   - Pre-cutoff co-occurrences: 29
   - First seen: 2018

3. **pre-trained language models** ⟷ **models** (`canon_Method_00004` / `canon_Other_00002`) · score=29.0000
   - Pre-cutoff co-occurrences: 29
   - First seen: 2019

4. **NLP tasks** ⟷ **model** (`canon_Material_02149` / `canon_Metric_00026`) · score=26.0000
   - Pre-cutoff co-occurrences: 26
   - First seen: 2018

5. **methods** ⟷ **framework** (`canon_Other_00006` / `canon_Other_00011`) · score=26.0000
   - Pre-cutoff co-occurrences: 26
   - First seen: 2018

6. **neural networks** ⟷ **model** (`canon_Method_00008` / `canon_Metric_00026`) · score=23.0000
   - Pre-cutoff co-occurrences: 23
   - First seen: 2018

7. **neural networks** ⟷ **models** (`canon_Method_00008` / `canon_Other_00002`) · score=22.0000
   - Pre-cutoff co-occurrences: 22
   - First seen: 2018

8. **methods** ⟷ **language models** (`canon_Other_00006` / `canon_Task_00018`) · score=22.0000
   - Pre-cutoff co-occurrences: 22
   - First seen: 2018

9. **Neural Machine Translation** ⟷ **model** (`canon_Material_02866` / `canon_Metric_00026`) · score=21.0000
   - Pre-cutoff co-occurrences: 21
   - First seen: 2018

10. **sequence-to-sequence model** ⟷ **model** (`canon_Method_00055` / `canon_Metric_00026`) · score=21.0000
   - Pre-cutoff co-occurrences: 21
   - First seen: 2018

## Top missed gaps (not materialized post-cutoff)

1. **approach** ⟷ **tasks** (`canon_Other_00004` / `canon_Other_00009`) · score=32.0000
   - Pre-cutoff co-occurrences: 32
   - First seen: 2018

2. **approach** ⟷ **framework** (`canon_Other_00004` / `canon_Other_00011`) · score=24.0000
   - Pre-cutoff co-occurrences: 24
   - First seen: 2018

3. **method** ⟷ **they** (`canon_Other_00003` / `canon_Other_00015`) · score=21.0000
   - Pre-cutoff co-occurrences: 21
   - First seen: 2018

4. **approach** ⟷ **they** (`canon_Other_00004` / `canon_Other_00015`) · score=21.0000
   - Pre-cutoff co-occurrences: 21
   - First seen: 2018

5. **pre-trained language models** ⟷ **it** (`canon_Method_00004` / `canon_Other_00005`) · score=21.0000
   - Pre-cutoff co-occurrences: 21
   - First seen: 2019

6. **models** ⟷ **them** (`canon_Other_00002` / `canon_Other_00017`) · score=21.0000
   - Pre-cutoff co-occurrences: 21
   - First seen: 2019

7. **approach** ⟷ **them** (`canon_Other_00004` / `canon_Other_00017`) · score=19.0000
   - Pre-cutoff co-occurrences: 19
   - First seen: 2018

8. **it** ⟷ **natural language processing** (`canon_Other_00005` / `canon_Task_00006`) · score=19.0000
   - Pre-cutoff co-occurrences: 19
   - First seen: 2018

9. **NLP** ⟷ **models** (`canon_Material_00146` / `canon_Other_00002`) · score=18.0000
   - Pre-cutoff co-occurrences: 18
   - First seen: 2018

10. **low** ⟷ **approach** (`canon_Metric_00321` / `canon_Other_00004`) · score=18.0000
   - Pre-cutoff co-occurrences: 18
   - First seen: 2018
