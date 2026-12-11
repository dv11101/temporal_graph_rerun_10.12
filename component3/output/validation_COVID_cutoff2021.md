# Component 3 — Retrospective Validation: COVID-19 (CS-adjacent)

**Cutoff year:** 2021  
**Post-cutoff window:** 2022–2024  
**Data source:** `cutoff_local_views` (leakage-free)  
**Scoring:** `cooccurrence`  
**Validation:** Post-cutoff co-mention check (lenient, Eq. 18)  

## Dataset

| Metric | Value |
|---|---:|
| Entities considered (cutoff train) | 4,515 |
| Relations considered (cutoff train) | 3,434 |
| Papers total | 1,200 |
| Papers pre-cutoff (≤2021) | 600 |
| Papers post-cutoff (>2021) | 600 |

## Results

| Metric | Value |
|---|---:|
| Candidate gaps scored | 75 |
| Hits (materialized, lenient) | 33 |
| Misses (not materialized) | 42 |
| **Hit rate** | **44.00%** |
| Wall-clock time | 0.27 s |

Note: title + abstract (cutoff views omit abstracts when unavailable).

## Top materialized gaps (post-cutoff co-mentions)

1. **Twitter** ⟷ **social media** (`canon_Material_00003` / `canon_Method_00085`) · score=14.0000
   - Pre-cutoff co-occurrences: 14
   - First seen: 2020

2. **social media** ⟷ **social** (`canon_Method_00085` / `canon_Task_00114`) · score=13.0000
   - Pre-cutoff co-occurrences: 13
   - First seen: 2020

3. **infodemic** ⟷ **social media** (`canon_Method_00033` / `canon_Method_00085`) · score=10.0000
   - Pre-cutoff co-occurrences: 10
   - First seen: 2020

4. **Twitter** ⟷ **COVID** (`canon_Material_00003` / `canon_Method_00009`) · score=8.0000
   - Pre-cutoff co-occurrences: 8
   - First seen: 2020

5. **social media** ⟷ **COVID-19** (`canon_Method_00085` / `canon_Task_00443`) · score=8.0000
   - Pre-cutoff co-occurrences: 8
   - First seen: 2020

6. **COVID** ⟷ **model** (`canon_Method_00009` / `canon_Method_01179`) · score=6.0000
   - Pre-cutoff co-occurrences: 6
   - First seen: 2020

7. **COVID** ⟷ **accuracy** (`canon_Method_00009` / `canon_Metric_00001`) · score=6.0000
   - Pre-cutoff co-occurrences: 6
   - First seen: 2020

8. **COVID** ⟷ **COVID-19** (`canon_Method_00009` / `canon_Task_00443`) · score=6.0000
   - Pre-cutoff co-occurrences: 6
   - First seen: 2020

9. **social media** ⟷ **social media platforms** (`canon_Method_00085` / `canon_Method_00193`) · score=6.0000
   - Pre-cutoff co-occurrences: 6
   - First seen: 2020

10. **social media** ⟷ **vaccine** (`canon_Method_00085` / `canon_Task_00003`) · score=6.0000
   - Pre-cutoff co-occurrences: 6
   - First seen: 2020

## Top missed gaps (not materialized post-cutoff)

1. **COVID** ⟷ **COV** (`canon_Method_00009` / `canon_Task_00017`) · score=24.0000
   - Pre-cutoff co-occurrences: 24
   - First seen: 2020

2. **COV** ⟷ **social** (`canon_Task_00017` / `canon_Task_00114`) · score=11.0000
   - Pre-cutoff co-occurrences: 11
   - First seen: 2020

3. **COVID-** ⟷ **COV** (`canon_Method_00007` / `canon_Task_00017`) · score=10.0000
   - Pre-cutoff co-occurrences: 10
   - First seen: 2019

4. **COV** ⟷ **COVID-19** (`canon_Task_00017` / `canon_Task_00443`) · score=8.0000
   - Pre-cutoff co-occurrences: 8
   - First seen: 2020

5. **fake news** ⟷ **fak** (`canon_Material_00043` / `canon_Method_01391`) · score=7.0000
   - Pre-cutoff co-occurrences: 7
   - First seen: 2020

6. **mis** ⟷ **COVID-19 misinformation** (`canon_Material_00046` / `canon_Other_00012`) · score=7.0000
   - Pre-cutoff co-occurrences: 7
   - First seen: 2020

7. **COVID** ⟷ **corona** (`canon_Method_00009` / `canon_Method_01482`) · score=7.0000
   - Pre-cutoff co-occurrences: 7
   - First seen: 2020

8. **COV** ⟷ **online** (`canon_Task_00017` / `canon_Task_00509`) · score=7.0000
   - Pre-cutoff co-occurrences: 7
   - First seen: 2020

9. **it** ⟷ **models** (`canon_Other_00006` / `canon_Other_00008`) · score=6.0000
   - Pre-cutoff co-occurrences: 6
   - First seen: 2019

10. **models** ⟷ **COV** (`canon_Other_00008` / `canon_Task_00017`) · score=6.0000
   - Pre-cutoff co-occurrences: 6
   - First seen: 2019
