# Component 3 — Retrospective Validation: NLP (ACL/arXiv)

**Cutoff year:** 2022  
**Post-cutoff window:** 2023–2024  
**Data source:** `cutoff_local_views` (leakage-free)  
**Scoring:** `cooccurrence`  
**Validation:** Post-cutoff co-mention check (lenient, Eq. 18)  

## Dataset

| Metric | Value |
|---|---:|
| Entities considered (cutoff train) | 17,556 |
| Relations considered (cutoff train) | 18,557 |
| Papers total | 2,800 |
| Papers pre-cutoff (≤2022) | 2,000 |
| Papers post-cutoff (>2022) | 800 |

## Results

| Metric | Value |
|---|---:|
| Candidate gaps scored | 75 |
| Hits (materialized, lenient) | 37 |
| Misses (not materialized) | 38 |
| **Hit rate** | **49.33%** |
| Wall-clock time | 0.94 s |

Note: title + abstract (cutoff views omit abstracts when unavailable).

## Top materialized gaps (post-cutoff co-mentions)

1. **model** ⟷ **framework** (`canon_Metric_00022` / `canon_Other_00012`) · score=34.0000
   - Pre-cutoff co-occurrences: 34
   - First seen: 2018

2. **NLP tasks** ⟷ **model** (`canon_Material_02107` / `canon_Metric_00022`) · score=23.0000
   - Pre-cutoff co-occurrences: 23
   - First seen: 2018

3. **pre-trained language models** ⟷ **model** (`canon_Method_00005` / `canon_Metric_00022`) · score=23.0000
   - Pre-cutoff co-occurrences: 23
   - First seen: 2018

4. **neural networks** ⟷ **model** (`canon_Method_00006` / `canon_Metric_00022`) · score=21.0000
   - Pre-cutoff co-occurrences: 21
   - First seen: 2018

5. **neural networks** ⟷ **models** (`canon_Method_00006` / `canon_Other_00002`) · score=21.0000
   - Pre-cutoff co-occurrences: 21
   - First seen: 2018

6. **sequence-to-sequence model** ⟷ **model** (`canon_Method_00043` / `canon_Metric_00022`) · score=21.0000
   - Pre-cutoff co-occurrences: 21
   - First seen: 2018

7. **model** ⟷ **Neural Machine Translation** (`canon_Metric_00022` / `canon_Task_00003`) · score=21.0000
   - Pre-cutoff co-occurrences: 21
   - First seen: 2018

8. **methods** ⟷ **framework** (`canon_Other_00006` / `canon_Other_00012`) · score=21.0000
   - Pre-cutoff co-occurrences: 21
   - First seen: 2018

9. **methods** ⟷ **language models** (`canon_Other_00006` / `canon_Task_00016`) · score=20.0000
   - Pre-cutoff co-occurrences: 20
   - First seen: 2018

10. **approach** ⟷ **representations** (`canon_Other_00004` / `canon_Other_00017`) · score=17.0000
   - Pre-cutoff co-occurrences: 17
   - First seen: 2018

## Top missed gaps (not materialized post-cutoff)

1. **approach** ⟷ **tasks** (`canon_Other_00004` / `canon_Other_00008`) · score=29.0000
   - Pre-cutoff co-occurrences: 29
   - First seen: 2018

2. **it** ⟷ **framework** (`canon_Other_00005` / `canon_Other_00012`) · score=25.0000
   - Pre-cutoff co-occurrences: 25
   - First seen: 2018

3. **approach** ⟷ **framework** (`canon_Other_00004` / `canon_Other_00012`) · score=18.0000
   - Pre-cutoff co-occurrences: 18
   - First seen: 2018

4. **task** ⟷ **baseline** (`canon_Metric_00095` / `canon_Other_00011`) · score=17.0000
   - Pre-cutoff co-occurrences: 17
   - First seen: 2018

5. **NLP** ⟷ **models** (`canon_Material_00358` / `canon_Other_00002`) · score=16.0000
   - Pre-cutoff co-occurrences: 16
   - First seen: 2018

6. **method** ⟷ **Neural Machine Translation** (`canon_Other_00003` / `canon_Task_00003`) · score=16.0000
   - Pre-cutoff co-occurrences: 16
   - First seen: 2018

7. **low** ⟷ **approach** (`canon_Metric_00300` / `canon_Other_00004`) · score=15.0000
   - Pre-cutoff co-occurrences: 15
   - First seen: 2018

8. **method** ⟷ **they** (`canon_Other_00003` / `canon_Other_00015`) · score=15.0000
   - Pre-cutoff co-occurrences: 15
   - First seen: 2018

9. **approach** ⟷ **them** (`canon_Other_00004` / `canon_Other_00019`) · score=15.0000
   - Pre-cutoff co-occurrences: 15
   - First seen: 2018

10. **it** ⟷ **natural language processing** (`canon_Other_00005` / `canon_Task_00006`) · score=15.0000
   - Pre-cutoff co-occurrences: 15
   - First seen: 2018
