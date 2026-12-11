# Component 3 — Retrospective Validation: COVID-19 (CS-adjacent)

**Cutoff year:** 2022  
**Post-cutoff window:** 2023–2024  
**Data source:** `cutoff_local_views` (leakage-free)  
**Scoring:** `cooccurrence`  
**Validation:** Post-cutoff co-mention check (lenient, Eq. 18)  

## Dataset

| Metric | Value |
|---|---:|
| Entities considered (cutoff train) | 5,837 |
| Relations considered (cutoff train) | 4,820 |
| Papers total | 1,200 |
| Papers pre-cutoff (≤2022) | 800 |
| Papers post-cutoff (>2022) | 400 |

## Results

| Metric | Value |
|---|---:|
| Candidate gaps scored | 75 |
| Hits (materialized, lenient) | 32 |
| Misses (not materialized) | 43 |
| **Hit rate** | **42.67%** |
| Wall-clock time | 0.29 s |

Note: title + abstract (cutoff views omit abstracts when unavailable).

## Top materialized gaps (post-cutoff co-mentions)

1. **accuracy** ⟷ **COVID** (`canon_Metric_00001` / `canon_Task_00827`) · score=11.0000
   - Pre-cutoff co-occurrences: 11
   - First seen: 2020

2. **COVID-19** ⟷ **COVID** (`canon_Task_00468` / `canon_Task_00827`) · score=11.0000
   - Pre-cutoff co-occurrences: 11
   - First seen: 2020

3. **social media platforms** ⟷ **social media** (`canon_Method_00121` / `canon_Task_00855`) · score=9.0000
   - Pre-cutoff co-occurrences: 9
   - First seen: 2020

4. **vaccine** ⟷ **social media** (`canon_Task_00006` / `canon_Task_00855`) · score=9.0000
   - Pre-cutoff co-occurrences: 9
   - First seen: 2020

5. **it** ⟷ **COVID** (`canon_Other_00007` / `canon_Task_00827`) · score=9.0000
   - Pre-cutoff co-occurrences: 9
   - First seen: 2021

6. **accuracy** ⟷ **models** (`canon_Metric_00001` / `canon_Other_00005`) · score=8.0000
   - Pre-cutoff co-occurrences: 8
   - First seen: 2019

7. **COVID-** ⟷ **social media** (`canon_Method_00007` / `canon_Task_00855`) · score=8.0000
   - Pre-cutoff co-occurrences: 8
   - First seen: 2020

8. **convolutional neural networks (CNNs** ⟷ **models** (`canon_Method_00110` / `canon_Other_00005`) · score=8.0000
   - Pre-cutoff co-occurrences: 8
   - First seen: 2020

9. **COVID-** ⟷ **models** (`canon_Method_00007` / `canon_Other_00005`) · score=7.0000
   - Pre-cutoff co-occurrences: 7
   - First seen: 2019

10. **Twitter** ⟷ **vaccine** (`canon_Material_00002` / `canon_Task_00006`) · score=7.0000
   - Pre-cutoff co-occurrences: 7
   - First seen: 2020

## Top missed gaps (not materialized post-cutoff)

1. **COV** ⟷ **COVID** (`canon_Task_00008` / `canon_Task_00827`) · score=44.0000
   - Pre-cutoff co-occurrences: 44
   - First seen: 2020

2. **COVID-** ⟷ **COV** (`canon_Method_00007` / `canon_Task_00008`) · score=15.0000
   - Pre-cutoff co-occurrences: 15
   - First seen: 2019

3. **COV** ⟷ **COVID-19** (`canon_Task_00008` / `canon_Task_00468`) · score=15.0000
   - Pre-cutoff co-occurrences: 15
   - First seen: 2020

4. **models** ⟷ **COV** (`canon_Other_00005` / `canon_Task_00008`) · score=12.0000
   - Pre-cutoff co-occurrences: 12
   - First seen: 2019

5. **it** ⟷ **COV** (`canon_Other_00007` / `canon_Task_00008`) · score=12.0000
   - Pre-cutoff co-occurrences: 12
   - First seen: 2020

6. **accuracy** ⟷ **COV** (`canon_Metric_00001` / `canon_Task_00008`) · score=11.0000
   - Pre-cutoff co-occurrences: 11
   - First seen: 2020

7. **fake news** ⟷ **fak** (`canon_Task_00723` / `canon_Task_00727`) · score=10.0000
   - Pre-cutoff co-occurrences: 10
   - First seen: 2020

8. **model** ⟷ **social media** (`canon_Method_01255` / `canon_Task_00855`) · score=10.0000
   - Pre-cutoff co-occurrences: 10
   - First seen: 2021

9. **model** ⟷ **methods** (`canon_Method_01255` / `canon_Other_00012`) · score=9.0000
   - Pre-cutoff co-occurrences: 9
   - First seen: 2019

10. **Twitter** ⟷ **accuracy** (`canon_Material_00002` / `canon_Metric_00001`) · score=9.0000
   - Pre-cutoff co-occurrences: 9
   - First seen: 2020
