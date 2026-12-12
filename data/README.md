# Data dictionary

All values are percentages of candidates entered for the subject, worldwide, in the June 2026 series, to one decimal place as published.
Cambridge notes that the figures may change after results enquiries.

## processed/igcse_june2026_cumulative.csv (58 rows, one per subject)

| Column | Meaning |
| --- | --- |
| `series` | Exam series, always `June 2026` |
| `subject` | Subject name exactly as printed by Cambridge |
| `subject_group` | This project's grouping (`src/subject_groups.py`), not Cambridge's |
| `cum_pct_Astar` | % achieving A* |
| `cum_pct_A` ... `cum_pct_G` | % achieving that grade **or above** (cumulative) |
| `pct_ungraded` | % ungraded (U). Equals 100 − `cum_pct_G` |

## processed/igcse_june2026_grade_shares_long.csv (58 × 9 = 522 rows)

| Column | Meaning |
| --- | --- |
| `grade` | A*, A, B, C, D, E, F, G or U |
| `pct_at_grade` | % achieving exactly this grade (difference of adjacent cumulative values) |
| `cum_pct_at_or_above` | Cumulative % as published (blank for U) |

## processed/igcse_9-1_june2026_cumulative.csv (27 rows)

Same layout on the 9-1 scale: `cum_pct_9` ... `cum_pct_1` are % achieving that grade or above, plus `pct_ungraded`.
`equivalent_A*-G_subject` names the A\*-G twin (for example `English as a First Language` → `First Language English`,
`Co-ordinated Science` → `Co-ordinated Sciences (Double)`). `processed/igcse_9-1_june2026_grade_shares_long.csv` is the long form (27 × 10 rows).

Cambridge offers the 9-1 versions to schools in administrative zone 3 and in UAE and Oman; the papers are identical to the A\*-G versions.
The scales share three anchor points: bottom of 7 = bottom of A, 4 = C, 1 = G. Grades 9, 8, 6, 5, 3 and 2 have no letter equivalent.

## external/igcse_prior_years_selected.csv (46 rows)

The same cumulative columns for **23 subjects** in **June 2024** and **June 2025**, from Cambridge's
[June 2025](https://www.cambridgeinternational.org/Images/743255-cambridge-igcse-june-2025-results-statistics.pdf) and
[June 2024](https://cambridgeinternational.org/Images/717825-cambridge-igcse-results-statistics-june-2024.pdf) results statistics.
These rows were transcribed, not parsed by `src/extract.py`; every row passes the same consistency checks. Spot-check them against the PDFs before publishing.

## Things to know

- **No candidate numbers.** The source gives percentages only, so subjects cannot be ranked by size and averages across subjects are unweighted.
- **Additional Mathematics** is graded A* to E. Its F and G columns repeat the E value, and everyone below E is ungraded.
- Rounding means per-grade shares in the long file can be off by 0.1.
- Cambridge warns that each June's figures reflect a different mix of schools and countries, so year-on-year changes are not like-for-like.

## Derived tables (reports/tables/)

- `subject_summary.csv`: A*, A-or-above, C-or-above, G-or-above, ungraded, modal grade, mean grade points (A*=8 … G=1, U=0) and C-or-above rank.
- `group_summary.csv`: medians by subject group.
- `scale_comparison_9-1_vs_A-G.csv`: for each of the 27 shared subjects, the 9-1 and A\*-G rates at the three anchors and the gaps in percentage points.
- `trend_2024_2026_selected.csv`: C-or-above for 2024 to 2026 and A-or-above for 2025 to 2026, with changes in percentage points.
