# Screening decisions and inter-rater agreement

Search, screening, and inter-rater agreement data for the systematic review
*Contactless photoplethysmography for psychological and affective state
assessment: a systematic review of measurement validity, model performance,
and clinical translation.*

The review follows the PRISMA 2020 statement. Records were screened
independently by two reviewers (A.E. and S.P.J.); disagreements were resolved
by discussion, with a third reviewer (M.E.) making the final decision where
consensus was not reached.

## Search and screening summary

Five databases were searched (search window 1 January 2016 to 1 August 2026),
with fields restricted to title, abstract, and author keywords. Executable
queries for each database are in [`search_strategies.md`](search_strategies.md).

| Database        | Records |
|-----------------|--------:|
| Scopus          |     249 |
| Web of Science  |     148 |
| IEEE Xplore     |     103 |
| Embase          |      60 |
| PubMed          |      46 |
| **Total**       | **606** |

PRISMA 2020 flow:

- Records identified (databases): **606**
- Duplicate records removed: **335**
- Records screened: **271**
- Excluded on publication type or language: **158**
  (conference 140, reviews 8, non-English 6, preprints/protocols 4)
- Journal research articles screened on title and abstract: **113**
- Excluded on topic: **74**
  (unrelated 67, keyword mismatch 4, non-human 2, not contactless PPG 1)
- Reports assessed for eligibility: **39**
- Excluded at full text (dataset / data-descriptor papers): **3**
- Studies included via the database searches: **36**
- Study identified via other methods (citation searching): **1**
- **Studies included: 37**

## Inter-rater agreement

Both reviewers screened independently. Agreement was assessed over the 264
records present in both screening sheets, using each reviewer's original
include/exclude call before reconciliation.

|                | S.P.J. Include | S.P.J. Exclude | Total |
|----------------|---------------:|---------------:|------:|
| **A.E. Include** |            33 |              3 |    36 |
| **A.E. Exclude** |             3 |            225 |   228 |
| **Total**        |            36 |            228 |   264 |

- Observed agreement: 258/264 (97.7%)
- **Cohen's kappa = 0.90 (95% CI 0.83 to 0.98)** — almost perfect agreement
  on the Landis & Koch scale.

The six disagreements were resolved by discussion with the third reviewer; the
final joint set is 37 studies.

## Reproducing the kappa

```
python scripts/cohens_kappa.py
```

The script reads `data/paired_screening_decisions.csv` and prints the 2x2 table
and Cohen's kappa with its 95% confidence interval.

## Contents

```
README.md                            this file
search_strategies.md                 executable query per database
data/
  screening_decisions.csv            all 271 deduplicated records (decision + reason)
  paired_screening_decisions.csv     264 co-screened records (A.E. and S.P.J. calls)
  included_studies.csv               the 37 included studies
scripts/
  cohens_kappa.py                    inter-rater agreement (kappa + 95% CI)
```
