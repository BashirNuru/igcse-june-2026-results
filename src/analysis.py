"""Build summary tables and figures from the processed IGCSE CSVs.

Usage: python src/analysis.py
Note: every average here is across subjects (each subject counts once).
The source gives percentages only, not candidate numbers, so nothing is
weighted by entries.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

from subject_groups import GROUP_ORDER

ROOT = Path(__file__).resolve().parents[1]
PROC = ROOT / "data" / "processed"
EXT = ROOT / "data" / "external"
FIG = ROOT / "reports" / "figures"
TAB = ROOT / "reports" / "tables"

# Palette: validated categorical slots and a blue ordinal ramp (dataviz reference palette)
GROUP_COLOURS = dict(zip(GROUP_ORDER, ["#257de0", "#f47230", "#00b894", "#f2a600"]))
BLUE, RED, GREY = "#257de0", "#ec4647", "#9c9c9c"
TEXT, TEXT2, GRID = "#191919", "#666666", "#e6e6e6"
GRADE_RAMP = ["#0e3d7e", "#1757ac", "#2370cd", "#338ced", "#519ced",
              "#6aabf1", "#84b9f3", "#b6d5f8", "#d0d0d0"]  # A* ... G, U
GRADE_LABELS = ["A*", "A", "B", "C", "D", "E", "F", "G", "U"]
POINTS = {"A*": 8, "A": 7, "B": 6, "C": 5, "D": 4, "E": 3, "F": 2, "G": 1, "U": 0}

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": GRID,
    "axes.labelcolor": TEXT2, "xtick.color": TEXT2, "ytick.color": TEXT,
    "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
    "grid.color": GRID, "grid.linewidth": 0.8, "axes.axisbelow": True,
    "figure.dpi": 150, "savefig.bbox": "tight",
})


def load():
    cum = pd.read_csv(PROC / "igcse_june2026_cumulative.csv")
    long = pd.read_csv(PROC / "igcse_june2026_grade_shares_long.csv")
    prior = pd.read_csv(EXT / "igcse_prior_years_selected.csv")
    return cum, long, prior


def load_91():
    return pd.read_csv(PROC / "igcse_9-1_june2026_cumulative.csv")


def compare_scales(cum, n91):
    """Compare each 9-1 subject with its A*-G twin at Cambridge's three anchor
    points: bottom of 7 = bottom of A, bottom of 4 = bottom of C,
    bottom of 1 = bottom of G. The papers are identical; the candidates are not
    (9-1 is offered to schools in administrative zone 3 and in UAE and Oman)."""
    ag = cum.set_index("subject")
    rows = []
    for _, r in n91.iterrows():
        twin = ag.loc[r["equivalent_A*-G_subject"]]
        rows.append({
            "subject_9_1": r.subject, "subject_A_G": r["equivalent_A*-G_subject"],
            "subject_group": r.subject_group,
            "pct_7_or_above": r.cum_pct_7, "pct_A_or_above": twin.cum_pct_A,
            "pct_4_or_above": r.cum_pct_4, "pct_C_or_above": twin.cum_pct_C,
            "pct_1_or_above": r.cum_pct_1, "pct_G_or_above": twin.cum_pct_G,
            "pct_9": r.cum_pct_9, "pct_Astar": twin.cum_pct_Astar,
        })
    c = pd.DataFrame(rows).set_index("subject_9_1")
    c["gap_top_pp"] = (c.pct_7_or_above - c.pct_A_or_above).round(1)
    c["gap_pass_pp"] = (c.pct_4_or_above - c.pct_C_or_above).round(1)
    c["gap_any_grade_pp"] = (c.pct_1_or_above - c.pct_G_or_above).round(1)
    c = c.sort_values("gap_pass_pp")
    c.to_csv(TAB / "scale_comparison_9-1_vs_A-G.csv")
    return c


def fig_scale_comparison(c):
    d = c.sort_values("gap_pass_pp")
    fig, ax = plt.subplots(figsize=(8.5, 8))
    y = range(len(d))
    ax.hlines(y, d.pct_C_or_above, d.pct_4_or_above, color=GRID, lw=2.5, zorder=1)
    ax.scatter(d.pct_C_or_above, y, s=40, color=GREY, zorder=2)
    ax.scatter(d.pct_4_or_above, y, s=48, color=BLUE, edgecolor="white", linewidth=1.2, zorder=3)
    for i, (x, g) in enumerate(zip(d[["pct_C_or_above", "pct_4_or_above"]].max(axis=1), d.gap_pass_pp)):
        ax.text(x + 1, i, f"{g:+.1f} pp", va="center", fontsize=7.5, color=TEXT2)
    ax.set_yticks(list(y), d.index, fontsize=8.5)
    ax.tick_params(axis="y", length=0)
    ax.grid(axis="y", visible=False)
    ax.set_xlim(55, 105)
    ax.set_xlabel("% of candidates at the pass anchor")
    from matplotlib.lines import Line2D
    mk = lambda col, l: Line2D([], [], marker="o", ls="", color=col, markersize=7, label=l)
    ax.legend(handles=[mk(GREY, "A*-G: C or above"), mk(BLUE, "9-1: 4 or above")],
              frameon=False, loc="upper left", bbox_to_anchor=(0, -0.07), ncol=2, fontsize=8.5)
    ax.set_title("Same papers, different cohorts: pass rates on the two scales, June 2026",
                 loc="left", color=TEXT, fontsize=12, pad=12)
    fig.savefig(FIG / "scale_comparison_pass.png")
    plt.close(fig)


def fig_91_pass(n91):
    d = n91.set_index("subject").sort_values("cum_pct_4")
    fig, ax = plt.subplots(figsize=(8, 7.5))
    ax.barh(d.index, d.cum_pct_4, color=d.subject_group.map(GROUP_COLOURS), height=0.72,
            edgecolor="white", linewidth=1)
    for i, v in enumerate(d.cum_pct_4):
        ax.text(v + 0.6, i, f"{v:.1f}", va="center", fontsize=7.5, color=TEXT2)
    ax.set_xlim(0, 105)
    ax.grid(axis="y", visible=False)
    ax.tick_params(axis="y", labelsize=8.5, length=0)
    ax.set_xlabel("% of candidates achieving grade 4 or above")
    present = [g for g in GROUP_ORDER if g in set(d.subject_group)]
    handles = [plt.Rectangle((0, 0), 1, 1, color=GROUP_COLOURS[g]) for g in present]
    ax.legend(handles, present, loc="upper left", bbox_to_anchor=(0, -0.07), ncol=2,
              frameon=False, fontsize=8.5)
    ax.set_title("Grade 4-or-above rate by subject, Cambridge IGCSE (9-1) June 2026",
                 loc="left", color=TEXT, fontsize=12, pad=12)
    fig.savefig(FIG / "pass_rate_by_subject_9-1.png")
    plt.close(fig)


def summarise(cum, long):
    shares = long.pivot(index="subject", columns="grade", values="pct_at_grade")[GRADE_LABELS]
    s = cum.set_index("subject")[["subject_group"]].copy()
    c = cum.set_index("subject")
    s["pct_Astar"] = c["cum_pct_Astar"]
    s["pct_A_or_above"] = c["cum_pct_A"]
    s["pct_C_or_above"] = c["cum_pct_C"]
    s["pct_G_or_above"] = c["cum_pct_G"]
    s["pct_ungraded"] = c["pct_ungraded"]
    s["modal_grade"] = shares.idxmax(axis=1)
    s["mean_grade_points"] = (shares.mul(pd.Series(POINTS)).sum(axis=1) / 100).round(2)
    s["rank_C_or_above"] = s["pct_C_or_above"].rank(ascending=False, method="min").astype(int)
    s = s.sort_values("pct_C_or_above", ascending=False)
    s.to_csv(TAB / "subject_summary.csv")

    g = s.groupby("subject_group").agg(
        subjects=("pct_C_or_above", "size"),
        median_C_or_above=("pct_C_or_above", "median"),
        median_A_or_above=("pct_A_or_above", "median"),
        median_ungraded=("pct_ungraded", "median"),
    ).reindex(GROUP_ORDER).round(1)
    g.to_csv(TAB / "group_summary.csv")
    return s, g, shares


def trend(cum, prior):
    now = cum.assign(year=2026)
    cols = ["year", "subject", "cum_pct_Astar", "cum_pct_A", "cum_pct_C", "pct_ungraded"]
    allyrs = pd.concat([prior[cols], now[now.subject.isin(prior.subject)][cols]])
    wide = allyrs.pivot(index="subject", columns="year")
    t = pd.DataFrame({
        "C_or_above_2024": wide[("cum_pct_C", 2024)],
        "C_or_above_2025": wide[("cum_pct_C", 2025)],
        "C_or_above_2026": wide[("cum_pct_C", 2026)],
        "A_or_above_2025": wide[("cum_pct_A", 2025)],
        "A_or_above_2026": wide[("cum_pct_A", 2026)],
    })
    t["change_C_2025_2026_pp"] = (t.C_or_above_2026 - t.C_or_above_2025).round(1)
    t["change_A_2025_2026_pp"] = (t.A_or_above_2026 - t.A_or_above_2025).round(1)
    t = t.sort_values("change_C_2025_2026_pp")
    t.to_csv(TAB / "trend_2024_2026_selected.csv")
    return t


def fig_pass_rates(s):
    d = s.sort_values("pct_C_or_above")
    fig, ax = plt.subplots(figsize=(8, 13))
    ax.barh(d.index, d.pct_C_or_above, color=d.subject_group.map(GROUP_COLOURS),
            height=0.72, edgecolor="white", linewidth=1)
    med = s.pct_C_or_above.median()
    ax.axvline(med, color=TEXT2, lw=1, ls="--")
    ax.text(med + 0.5, len(d) - 0.2, f"median {med:.1f}%", color=TEXT2, fontsize=9, va="bottom")
    for i, v in enumerate(d.pct_C_or_above):
        ax.text(v + 0.6, i, f"{v:.1f}", va="center", fontsize=7.5, color=TEXT2)
    ax.set_xlim(0, 105)
    ax.set_ylim(-0.7, len(d) - 0.3)
    ax.grid(axis="y", visible=False)
    ax.tick_params(axis="y", labelsize=8, length=0)
    ax.set_xlabel("% of candidates achieving grade C or above")
    handles = [plt.Rectangle((0, 0), 1, 1, color=GROUP_COLOURS[g]) for g in GROUP_ORDER]
    ax.legend(handles, GROUP_ORDER, loc="upper left", bbox_to_anchor=(0, -0.035), ncol=2,
              frameon=False, fontsize=8.5)
    ax.set_title("C-or-above rate by subject, Cambridge IGCSE June 2026",
                 loc="left", color=TEXT, fontsize=12, pad=12)
    fig.savefig(FIG / "pass_rate_by_subject.png")
    plt.close(fig)


def fig_grade_profile(shares, s):
    pick = ["Mathematics", "Additional Mathematics", "International Mathematics", "Biology",
            "Chemistry", "Physics", "Computer Science", "First Language English",
            "English as a Second Language", "Business Studies", "Economics", "Geography",
            "Enterprise", "Sanskrit"]
    d = shares.loc[pick[::-1]]
    fig, ax = plt.subplots(figsize=(9, 6.2))
    left = pd.Series(0.0, index=d.index)
    for g, col in zip(GRADE_LABELS, GRADE_RAMP):
        ax.barh(d.index, d[g], left=left, color=col, height=0.7, edgecolor="white", linewidth=1.2, label=g)
        for i, (v, l) in enumerate(zip(d[g], left)):
            if v >= 7:
                ax.text(l + v / 2, i, f"{v:.0f}", ha="center", va="center", fontsize=7.5,
                        color="white" if GRADE_LABELS.index(g) < 5 else TEXT)
        left += d[g]
    ax.set_xlim(0, 100)
    ax.grid(False)
    ax.tick_params(axis="y", length=0)
    ax.set_xlabel("% of candidates at each grade")
    ax.legend(ncol=9, loc="lower left", bbox_to_anchor=(0, 1.0), frameon=False, fontsize=8.5,
              handlelength=1.2, columnspacing=1.0)
    ax.set_title("Grade profile of selected subjects, June 2026", loc="left",
                 color=TEXT, fontsize=12, pad=28)
    fig.savefig(FIG / "grade_profile_selected.png")
    plt.close(fig)


def fig_top_vs_pass(s):
    fig, ax = plt.subplots(figsize=(8.5, 6))
    ax.scatter(s.pct_C_or_above, s.pct_A_or_above, s=42, color=BLUE,
               edgecolor="white", linewidth=1.5, zorder=3)
    # (dx, dy) label offsets in points, hand-placed to avoid collisions
    label = {"Mandarin Chinese (Foreign Language)": (-7, 0), "Italian": (-7, 0), "Malay": (-7, 0),
             "Sanskrit": (7, 0), "Enterprise": (7, 0), "Travel & Tourism": (7, 0),
             "Mathematics": (0, -11), "Additional Mathematics": (7, -3), "Art and Design": (-7, 6),
             "Food & Nutrition": (7, -5), "World Literature": (-7, 4), "First Language French": (7, -7),
             "German": (7, 4), "Spanish": (-7, 2), "Combined Science": (-7, 5), "Latin": (7, 0)}
    for name, (dx, dy) in label.items():
        x, y = s.loc[name, ["pct_C_or_above", "pct_A_or_above"]]
        ax.annotate(name, (x, y), xytext=(dx, dy), textcoords="offset points",
                    ha="right" if dx < 0 else ("center" if dx == 0 else "left"), va="center",
                    fontsize=7.5, color=TEXT2)
    ax.set_xlabel("% achieving C or above")
    ax.set_ylabel("% achieving A or above (A*/A)")
    ax.set_xlim(48, 100)
    ax.set_ylim(0, 100)
    ax.set_title("Top grades against pass rate, one dot per subject", loc="left",
                 color=TEXT, fontsize=12, pad=12)
    fig.savefig(FIG / "top_grades_vs_pass_rate.png")
    plt.close(fig)


def fig_trend(t):
    d = t.sort_values("change_C_2025_2026_pp")
    fig, ax = plt.subplots(figsize=(8.5, 7.5))
    y = range(len(d))
    ax.hlines(y, d.C_or_above_2025, d.C_or_above_2026, color=GRID, lw=2.5, zorder=1)
    ax.scatter(d.C_or_above_2025, y, s=36, color=GREY, zorder=2, label="June 2025")
    col = [BLUE if c > 0 else RED if c < 0 else TEXT2 for c in d.change_C_2025_2026_pp]
    ax.scatter(d.C_or_above_2026, y, s=48, color=col, edgecolor="white", linewidth=1.2, zorder=3)
    for i, (x, c) in enumerate(zip(d[["C_or_above_2025", "C_or_above_2026"]].max(axis=1),
                                   d.change_C_2025_2026_pp)):
        ax.text(x + 1, i, f"{c:+.1f} pp", va="center", fontsize=7.5, color=TEXT2)
    ax.set_yticks(list(y), d.index, fontsize=8.5)
    ax.tick_params(axis="y", length=0)
    ax.grid(axis="y", visible=False)
    ax.set_xlabel("% achieving C or above")
    ax.set_xlim(40, 103)
    from matplotlib.lines import Line2D
    mk = lambda c, l: Line2D([], [], marker="o", ls="", color=c, markersize=7, label=l)
    ax.legend(handles=[mk(GREY, "June 2025"), mk(BLUE, "June 2026, up"), mk(RED, "June 2026, down"),
                       mk(TEXT2, "June 2026, unchanged")], frameon=False, loc="lower right", fontsize=8.5)
    ax.set_title("Change in C-or-above rate, June 2025 to June 2026 (23 subjects)", loc="left",
                 color=TEXT, fontsize=12, pad=12)
    fig.savefig(FIG / "change_2025_to_2026.png")
    plt.close(fig)


def fig_ungraded(s):
    d = s.sort_values("pct_ungraded").tail(12)
    fig, ax = plt.subplots(figsize=(8, 4.6))
    ax.barh(d.index, d.pct_ungraded, color=BLUE, height=0.7)
    for i, v in enumerate(d.pct_ungraded):
        ax.text(v + 0.2, i, f"{v:.1f}%", va="center", fontsize=8, color=TEXT2)
    ax.grid(axis="y", visible=False)
    ax.tick_params(axis="y", length=0, labelsize=9)
    ax.set_xlabel("% of candidates ungraded (U)")
    ax.set_title("Subjects with the highest share of ungraded candidates", loc="left",
                 color=TEXT, fontsize=12, pad=12)
    fig.savefig(FIG / "ungraded_share.png")
    plt.close(fig)


def main():
    FIG.mkdir(parents=True, exist_ok=True)
    TAB.mkdir(parents=True, exist_ok=True)
    cum, long, prior = load()
    s, g, shares = summarise(cum, long)
    t = trend(cum, prior)
    fig_pass_rates(s)
    fig_grade_profile(shares, s)
    fig_top_vs_pass(s)
    fig_trend(t)
    fig_ungraded(s)
    n91 = load_91()
    c = compare_scales(cum, n91)
    fig_91_pass(n91)
    fig_scale_comparison(c)
    print(f"{len(s)} subjects; tables in {TAB.relative_to(ROOT)}, figures in {FIG.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
