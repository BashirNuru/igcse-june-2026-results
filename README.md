# Cambridge IGCSE June 2026 results: a data project

A reproducible dataset and analysis built from Cambridge International's June 2026 results statistics for
**Cambridge IGCSE (A\* to G, 58 subjects)** and **Cambridge IGCSE (9-1, 27 subjects)**. The project turns both PDFs into
tidy CSVs, then compares subjects on pass rates, top grades and ungraded shares, compares the two grading scales on
the same papers, and tracks 23 subjects from June 2024 to June 2026.

**Headline:** across 58 subjects, the median share of candidates reaching **grade C or above was 82.5%**, and the median
share reaching **A or A\*** was 39.4%. Language subjects top both lists; Enterprise, Sanskrit and Travel & Tourism sit at the bottom.

> The source gives percentages only, with **no candidate numbers**. Every average here counts each subject once and is
> not weighted by entries, and subjects cannot be ranked by size.

## Key findings

| Finding | Figure |
| --- | --- |
| Median C-or-above rate across subjects | 82.5% |
| Subjects with 80% or more at C or above | 32 of 58 |
| Subjects below 70% at C or above | 6: Food & Nutrition, Latin, Art and Design, Travel & Tourism, Sanskrit, Enterprise |
| Highest C-or-above | Mandarin Chinese (Foreign Language) 97.6%, Italian 95.3%, World Literature 94.7% |
| Lowest C-or-above | Enterprise 51.6%, Sanskrit 53.3%, Travel & Tourism 56.2% |
| Highest A*/A share | Mandarin Chinese (FL) 91.0%, Italian 85.8%, Malay 80.5% |
| Lowest A*/A share | Enterprise 7.6%, Travel & Tourism 13.1%, Food & Nutrition 18.9% |
| Subjects where A* is the most common grade | 15 of 58 |
| Mathematics | 72.9% C or above, 34.7% A*/A, 7.1% ungraded |
| Highest ungraded share | Sanskrit 17.5%, Mathematics 7.1%, Additional Mathematics 6.3% |
| 2025 to 2026, 23 comparable subjects | 13 up, 8 down, 2 flat; median change +0.2 pp |
| 9-1 median rate at grade 4 or above (27 subjects) | 89.1% |
| 9-1 vs A\*-G on the same papers | 9-1 cohort higher at the pass anchor in 24 of 27 subjects; median +6.7 pp (4+ vs C+) and +12.7 pp (7+ vs A+) |

### Pass rates by subject

![C-or-above rate by subject](reports/figures/pass_rate_by_subject.png)

By group (this project's own grouping), the median C-or-above rate is 88.7% for languages and literature, 80.1% for
maths, science and computing, 79.1% for humanities and social sciences, and 71.3% for business, creative and vocational subjects.

### Top grades concentrate in language papers

![A*/A share against C-or-above rate](reports/figures/top_grades_vs_pass_rate.png)

Foreign and second-language papers such as Mandarin, Italian, Malay, Arabic and Spanish combine high pass rates with
very high A*/A shares. These entries often include candidates with home-language exposure, so they say more about
who enters than about how hard the paper is. Sanskrit is the outlier: 31.1% got A* but 17.5% were ungraded.

### Grade profiles of core subjects

![Grade profile of selected subjects](reports/figures/grade_profile_selected.png)

Mathematics has a wide spread: 18.9% A* and 7.1% U. International Mathematics (85.8% C or above) and Additional
Mathematics (86.1%) score far higher, as their candidates are typically stronger mathematicians. Among the sciences,
Chemistry (82.9%) and Physics (81.5%) are ahead of Biology (77.1%) and Combined Science (70.0%).

### Ungraded candidates

![Highest ungraded shares](reports/figures/ungraded_share.png)

Additional Mathematics is graded A* to E only, so all candidates below E are ungraded.

### Change since June 2025

![Change in C-or-above rate, June 2025 to June 2026](reports/figures/change_2025_to_2026.png)

Most core subjects were stable or slightly up. Economics has risen two years running (73.9% → 77.6% → 79.1%), as has
Biology (74.6% → 75.2% → 77.1%). Accounting gained 2.5 pp at C or above and 5.6 pp at A*/A. Enterprise fell 7.6 pp
to 51.6%. Cambridge warns that each series has a different mix of schools and countries, so these are not like-for-like changes.

### The 9-1 scale: same papers, stronger results

![Pass rates on the two scales](reports/figures/scale_comparison_pass.png)

Cambridge offers 27 syllabuses on a 9-1 scale to schools in administrative zone 3 and in UAE and Oman, and states the
papers are identical to the A\*-G versions. The scales share three anchor points
([Cambridge factsheet](https://www.cambridgeinternational.org/Images/412121-igcse-9-1-grading-factsheet.pdf)):
the bottom of 7 matches the bottom of A, 4 matches C, and 1 matches G. Compared at those anchors, the 9-1 cohort did
better in 24 of 27 subjects. The gaps are widest in History (+20.0 pp at 4/C), Geography (+18.0 pp) and ICT (+14.8 pp),
and widest of all at the top: 72.3% of 9-1 History candidates got 7 or above against 33.8% at A or above.
Art and Design (-4.1 pp), Co-ordinated Science (-1.7 pp) and Arabic (-1.4 pp) are the exceptions. Because the papers
are the same, these gaps describe the cohorts who sit each version, not how hard the grading is.

![Grade 4-or-above rate by subject, 9-1](reports/figures/pass_rate_by_subject_9-1.png)

## Repository layout

```
.
├── data/
│   ├── raw/                      # source PDF goes here (not committed)
│   ├── processed/
│   │   ├── igcse_june2026_cumulative.csv              # A*-G, 58 subjects, wide
│   │   ├── igcse_june2026_grade_shares_long.csv       # A*-G per-grade shares, long
│   │   ├── igcse_9-1_june2026_cumulative.csv          # 9-1, 27 subjects, wide
│   │   └── igcse_9-1_june2026_grade_shares_long.csv   # 9-1 per-grade shares, long
│   ├── external/
│   │   └── igcse_prior_years_selected.csv         # June 2024 and 2025, 23 subjects
│   └── README.md                 # data dictionary
├── notebooks/analysis.ipynb      # executed walkthrough
├── reports/
│   ├── figures/                  # PNG charts used above
│   └── tables/                   # subject, group, trend and 9-1 vs A*-G summaries
├── src/
│   ├── extract.py                # both PDFs -> processed CSVs, with consistency checks
│   ├── subject_groups.py         # subject -> group mapping, 9-1 -> A*-G name mapping
│   └── analysis.py               # tables and figures
├── Makefile
├── requirements.txt
├── CITATION.cff
└── LICENSE
```

## Reproduce

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt          # plus poppler's pdftotext
# download both PDFs into data/raw/ (see data/raw/README.md)
make all                                 # dataset -> figures -> executed notebook
```

`make dataset` fails loudly if any row breaks the checks (cumulative values must never fall, and G-or-above plus
ungraded must equal 100), or if a new subject has no group.

## Ideas for further work

- Add candidate numbers if Cambridge or a country board publishes them, to weight averages by entries.
- Extend the time series to more years and to the November series.
- Compare with Cambridge O Level statistics, or with KCSE results for Kenya.

## Source and licence

Results statistics © Cambridge International, from
[cambridgeinternational.org](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-upper-secondary/cambridge-igcse/results-statistics/).
Figures may change following results enquiries. Code and derived tables: MIT licence.
