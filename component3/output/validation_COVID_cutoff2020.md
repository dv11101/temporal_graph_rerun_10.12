# Component 3 — Retrospective Validation: COVID-19 (CS-adjacent)

**Cutoff year:** 2020  
**Post-cutoff window:** 2021–2024  
**Data source:** `cutoff_local_views` (leakage-free)  
**Scoring:** `cooccurrence`  
**Validation:** Post-cutoff co-mention check (lenient, Eq. 18)  

## Dataset

| Metric | Value |
|---|---:|
| Entities considered (cutoff train) | 3,257 |
| Relations considered (cutoff train) | 2,204 |
| Papers total | 1,200 |
| Papers pre-cutoff (≤2020) | 400 |
| Papers post-cutoff (>2020) | 800 |

## Results

| Metric | Value |
|---|---:|
| Candidate gaps scored | 75 |
| Hits (materialized, lenient) | 27 |
| Misses (not materialized) | 48 |
| **Hit rate** | **36.00%** |
| Wall-clock time | 0.27 s |

Note: title + abstract (cutoff views omit abstracts when unavailable).

## Top materialized gaps (post-cutoff co-mentions)

1. **social media** ⟷ **social** (`canon_Method_00053` / `canon_Task_00510`) · score=8.0000
   - Pre-cutoff co-occurrences: 8
   - First seen: 2020

2. **Twitter** ⟷ **social media** (`canon_Material_00005` / `canon_Method_00053`) · score=6.0000
   - Pre-cutoff co-occurrences: 6
   - First seen: 2020

3. **misinformation** ⟷ **social** (`canon_Task_00389` / `canon_Task_00510`) · score=5.0000
   - Pre-cutoff co-occurrences: 5
   - First seen: 2019

4. **corona** ⟷ **COVID** (`canon_Material_00010` / `canon_Method_00015`) · score=5.0000
   - Pre-cutoff co-occurrences: 5
   - First seen: 2020

5. **social media** ⟷ **social media platforms** (`canon_Method_00053` / `canon_Method_00133`) · score=5.0000
   - Pre-cutoff co-occurrences: 5
   - First seen: 2020

6. **social media** ⟷ **infodemic** (`canon_Method_00053` / `canon_Method_00134`) · score=5.0000
   - Pre-cutoff co-occurrences: 5
   - First seen: 2020

7. **social media** ⟷ **COVID-19** (`canon_Method_00053` / `canon_Task_00411`) · score=5.0000
   - Pre-cutoff co-occurrences: 5
   - First seen: 2020

8. **misinformation** ⟷ **COVID-19** (`canon_Task_00389` / `canon_Task_00411`) · score=5.0000
   - Pre-cutoff co-occurrences: 5
   - First seen: 2020

9. **Twitter** ⟷ **social** (`canon_Material_00005` / `canon_Task_00510`) · score=4.0000
   - Pre-cutoff co-occurrences: 4
   - First seen: 2019

10. **non** ⟷ **COVID-** (`canon_Method_00024` / `canon_Method_00048`) · score=4.0000
   - Pre-cutoff co-occurrences: 4
   - First seen: 2019

## Top missed gaps (not materialized post-cutoff)

1. **mis** ⟷ **misinformation** (`canon_Material_00031` / `canon_Task_00389`) · score=13.0000
   - Pre-cutoff co-occurrences: 13
   - First seen: 2020

2. **corona** ⟷ **COV** (`canon_Material_00010` / `canon_Task_00072`) · score=11.0000
   - Pre-cutoff co-occurrences: 11
   - First seen: 2020

3. **COVID** ⟷ **COV** (`canon_Method_00015` / `canon_Task_00072`) · score=10.0000
   - Pre-cutoff co-occurrences: 10
   - First seen: 2020

4. **mis** ⟷ **COVID-19 misinformation** (`canon_Material_00031` / `canon_Other_00010`) · score=6.0000
   - Pre-cutoff co-occurrences: 6
   - First seen: 2020

5. **COVID-** ⟷ **COV** (`canon_Method_00048` / `canon_Task_00072`) · score=5.0000
   - Pre-cutoff co-occurrences: 5
   - First seen: 2019

6. **COVID-19 misinformation** ⟷ **COV** (`canon_Other_00010` / `canon_Task_00072`) · score=5.0000
   - Pre-cutoff co-occurrences: 5
   - First seen: 2020

7. **non** ⟷ **models** (`canon_Method_00024` / `canon_Other_00008`) · score=4.0000
   - Pre-cutoff co-occurrences: 4
   - First seen: 2019

8. **DL** ⟷ **accuracy** (`canon_Method_00026` / `canon_Metric_00001`) · score=4.0000
   - Pre-cutoff co-occurrences: 4
   - First seen: 2019

9. **model** ⟷ **it** (`canon_Other_00004` / `canon_Other_00006`) · score=4.0000
   - Pre-cutoff co-occurrences: 4
   - First seen: 2019

10. **it** ⟷ **framework** (`canon_Other_00006` / `canon_Other_00017`) · score=4.0000
   - Pre-cutoff co-occurrences: 4
   - First seen: 2019
