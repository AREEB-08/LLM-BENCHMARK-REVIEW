"""Figures for what_to_do_next.md.

    python docs/what_to_do_next/make_figures.py        (run from the repository root)

The counts in the progress chart are read from the project files, so re-running this script after new work
updates the chart:
  - related papers   : 'My status' column of the spreadsheet
  - claims           : comparison/tables/claims_check.csv
  - notebook checks  : comparison/tables/check_summary.csv
Everything else (sections written, analyses coded, ...) is set in PROGRESS below.
"""
import os
import textwrap

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.dirname(os.path.abspath(__file__))

# palette (dataviz reference palette, light mode)
INK, INK2, MUTED = "#0b0b0b", "#52514e", "#8a8984"
LINE, TRACK, PANEL = "#c9c8c2", "#e8e7e3", "#f3f3f1"
BLUE, BLUE_DARK, BLUE_LIGHT, BLUE_PALE = "#2a78d6", "#1c5cab", "#b7d3f6", "#e6f0fc"
ORANGE = "#eb6834"
plt.rcParams.update({"font.family": ["Calibri", "DejaVu Sans"], "font.size": 11, "text.color": INK,
                     "savefig.facecolor": "white", "figure.facecolor": "white"})
DPI = 200


def box(ax, x, y, w, h, fc="white", ec=LINE, lw=1.2, ls="-", r=0.012):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}", fc=fc, ec=ec, lw=lw,
                                ls=ls, mutation_aspect=1))


def text(ax, x, y, s, size=11, color=INK, weight="normal", ha="center", va="center", wrap=None, ls=1.25, bg=None):
    if wrap:
        s = "\n".join(textwrap.fill(p, wrap) for p in s.split("\n"))
    bbox = dict(fc=bg, ec="none", pad=2) if bg else None
    ax.text(x, y, s, fontsize=size, color=color, fontweight=weight, ha=ha, va=va, linespacing=ls, bbox=bbox)


def arrow(ax, x0, y0, x1, y1, color=MUTED, ls="-", lw=1.4, rad=0.0):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=12, color=color, lw=lw,
                                 ls=ls, connectionstyle=f"arc3,rad={rad}"))


def canvas(w, h):
    fig = plt.figure(figsize=(w, h))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.axis("off")
    return fig, ax


# --------------------------------------------------------------------------- 1. the idea and the hypotheses
def fig_idea():
    W, H = 13.0, 6.8
    fig, ax = canvas(W, H)
    box(ax, 0.15, 5.95, W - 0.3, 0.7, fc=PANEL, ec=LINE)
    text(ax, W / 2, 6.3, "RQ0 · What do the exams test, and how has that changed since 2020?   "
         "(a description, so no hypothesis)", size=12.5, weight="bold")

    stages = [
        ("1 · Built", "Who writes the exam,\nand in which country?", "RQ1"),
        ("2 · Chosen", "Which companies show it\nin their model reports?", "RQ2 · RQ4b"),
        ("3 · Reported", "Are the scores complete\nand honest?", "RQ4a · RQ4c"),
        ("4 · Too easy", "Top models all score\nnear the maximum", "RQ3"),
        ("5 · Dropped", "Nobody reports it any more;\na harder exam replaces it", "RQ3"),
    ]
    n, gap = len(stages), 0.28
    bw = (W - 0.3 - gap * (n - 1)) / n
    xs = [0.15 + i * (bw + gap) for i in range(n)]
    for i, (title, sub, rq) in enumerate(stages):
        x = xs[i]
        box(ax, x, 3.95, bw, 1.6, fc="white", ec=LINE, lw=1.4)
        text(ax, x + bw / 2, 5.18, title, size=14, weight="bold")
        text(ax, x + bw / 2, 4.58, sub, size=11, color=INK2)
        text(ax, x + bw / 2, 4.15, rq, size=11.5, color=BLUE, weight="bold")
        if i < n - 1:
            arrow(ax, x + bw + 0.03, 4.75, x + bw + gap - 0.03, 4.75)
    # succession loop
    ax.plot([xs[-1] + bw / 2, xs[-1] + bw / 2, xs[0] + bw / 2, xs[0] + bw / 2], [5.55, 5.75, 5.75, 5.57],
            color=MUTED, lw=1.2, ls=(0, (4, 3)))
    arrow(ax, xs[0] + bw / 2, 5.65, xs[0] + bw / 2, 5.56, color=MUTED)
    text(ax, W / 2, 5.75, "the replacement exam starts its own life (succession)", size=10, color=INK2, bg="white")

    hyps = {
        0: [("H1", "A few countries write most exams, even more than their share of AI research.")],
        1: [("H2", "Companies prefer exams written in their own region (home bias)."),
            ("H5", "Companies prefer exams they wrote or paid for themselves.")],
        2: [("H4", "A company that falls behind on an exam tends to stop reporting it."),
            ("H6", "Companies' own scores differ from independent re-tests.")],
        3: [("H3", "Exams written by experts take longer to become too easy.")],
        4: [("", "Which exam replaces which is mapped and described (exploratory).")],
    }
    for i, items in hyps.items():
        x = xs[i]
        y_top = 3.7
        for code, s in items:
            h = 1.05
            fc = BLUE_PALE if code else "white"
            ec = BLUE_LIGHT if code else LINE
            box(ax, x, y_top - h, bw, h, fc=fc, ec=ec, ls="-" if code else (0, (3, 2)))
            if code:
                text(ax, x + 0.14, y_top - 0.22, code, size=12, color=BLUE_DARK, weight="bold", ha="left")
                text(ax, x + 0.14, y_top - 0.62, s, size=10.5, ha="left", wrap=31)
            else:
                text(ax, x + bw / 2, y_top - h / 2, s, size=10.5, color=INK2, wrap=31)
            y_top -= h + 0.15
        ax.plot([x + bw / 2, x + bw / 2], [3.95, 3.7], color=LINE, lw=1.2)

    box(ax, 0.15, 0.2, W - 0.3, 0.95, fc=PANEL, ec=LINE)
    text(ax, 0.4, 0.83, "RQ5 · AI agents (models that take actions, not just answer)", size=12.5, weight="bold",
         ha="left")
    text(ax, 0.4, 0.45, "H7", size=12, color=BLUE_DARK, weight="bold", ha="left")
    text(ax, 0.8, 0.45, "Fewer than half of agent results say what the run cost or how many attempts it took, "
         "so results cannot be compared fairly.", size=11, ha="left")
    fig.savefig(os.path.join(OUT, "fig_a_idea_hypotheses.png"), dpi=DPI)
    plt.close(fig)


# --------------------------------------------------------------------------- 2. progress bars (real counts)
def counts():
    import openpyxl

    ws = openpyxl.load_workbook(os.path.join(ROOT, "LLM benchmark review - related papers scored.xlsx"),
                                read_only=True).worksheets[0]
    rows = list(ws.iter_rows(values_only=True))
    i = list(rows[0]).index("My status")
    st = pd.Series([r[i] for r in rows[1:] if any(r)]).value_counts()
    claims = pd.read_csv(os.path.join(ROOT, "comparison", "tables", "claims_check.csv"))["status"]
    checks = pd.read_csv(os.path.join(ROOT, "comparison", "tables", "check_summary.csv"), encoding="utf-8-sig")
    tbd = checks.loc[checks["check"].str.startswith("E8"), "detail"].str.extract(r"(\d+)")[0].astype(int).iloc[0]
    return {
        "papers_done": int(st.get("Downloaded", 0)), "papers_need": int(st.get("Downloaded", 0) + st.get("To get", 0)),
        "claims_ok": int(claims.str.startswith(("VERIFIED", "RECOMPUTED")).sum()), "claims_all": int(len(claims)),
        "checks_pass": int((checks["status"] == "PASS").sum()),
        "checks_scored": int(checks["status"].isin(["PASS", "WARN", "FAIL"]).sum()),
        "tbd": int(tbd),
    }


def fig_progress(c):
    PROGRESS = [  # label, done, total, note
        ("Paper sections written", 11, 11, "Sections I–XI, 15 pages before the references"),
        ("Tables and figures made from data", 14, 14, "Tables I–X and Figs 1–4, checked cell by cell"),
        ("Related papers downloaded", c["papers_done"], c["papers_need"],
         f"{c['papers_need'] - c['papers_done']} still to get (see NEEDS_BROWSER.md)"),
        ("Numbers from other papers checked", c["claims_ok"], c["claims_all"],
         f"{c['claims_all'] - c['claims_ok']} have no local copy of the source"),
        ("Notebook checks passing", c["checks_pass"], c["checks_scored"], "the other one is a warning, not a failure"),
        ("Analyses written in code", 7, 8, "RQ0 and a few extras missing; tested on fake data only"),
        ("Pilot on real 2025 data", 0, 9, "Table VIII: 9 empty cells"),
        ("Protocol registered on OSF", 0, 1, "needed before screening starts"),
        ("Search, screening and data coding", 0, 1, "the main data collection"),
        ("Placeholders [TBD] filled in the paper", 0, c["tbd"], "filled from the real results"),
    ]
    n = len(PROGRESS)
    fig, ax = plt.subplots(figsize=(12.5, 0.52 * n + 0.9))
    fig.subplots_adjust(left=0.29, right=0.985, top=0.93, bottom=0.06)
    for k, (label, done, total, note) in enumerate(PROGRESS):
        y = n - 1 - k
        frac = done / total if total else 0
        ax.barh(y, 1, height=0.56, color=TRACK, zorder=1)
        if frac > 0:
            ax.barh(y, frac, height=0.56, color=BLUE, zorder=2)
        status = f"{done} of {total}" if total > 1 else ("done" if done else "not started")
        if total > 1:
            status += f"  ({round(100 * frac)}%)"
        if frac == 0:
            status = ("not started" if total == 1 else f"0 of {total}")
        inside = frac >= 0.55
        ax.text(0.015 if not inside else frac - 0.015, y, status, va="center", ha="left" if not inside else "right",
                fontsize=11, color="white" if inside else INK, fontweight="bold", zorder=3)
        ax.text(1.02, y, note, va="center", ha="left", fontsize=10, color=INK2)
        ax.text(-0.02, y, label, va="center", ha="right", fontsize=11.5, color=INK, transform=ax.transData)
    ax.axhline(n - 6.5, color=LINE, lw=1, ls=(0, (4, 3)))
    ax.text(-0.02, n - 6.5, "done or nearly done  ↑   to do  ↓", ha="right", va="center", fontsize=9.5, color=MUTED,
            backgroundcolor="white")
    ax.set_xlim(0, 1.0)
    ax.set_ylim(-0.6, n - 0.4)
    ax.axis("off")
    fig.subplots_adjust(right=0.70)
    fig.savefig(os.path.join(OUT, "fig_b_progress.png"), dpi=DPI)
    plt.close(fig)


# --------------------------------------------------------------------------- 3. roadmap
STATUS_STYLE = {
    "Done": dict(fc=BLUE_DARK, ec=BLUE_DARK, tc="white", ls="-"),
    "Mostly done": dict(fc=BLUE_LIGHT, ec=BLUE_LIGHT, tc=INK, ls="-"),
    "Next": dict(fc="white", ec=ORANGE, tc=INK, ls="-"),
    "Not started": dict(fc="white", ec=MUTED, tc=INK2, ls=(0, (3, 2))),
}


def fig_roadmap():
    steps = [
        ("Idea and six research questions", "Done"),
        ("Protocol and paper draft (15 pages)", "Done"),
        ("Related papers and fact-checks", "Mostly done"),
        ("Checking notebook and analysis code", "Mostly done"),
        ("Pilot on 2025 data (Table VIII)", "Next"),
        ("Fix the analysis rules and register on OSF", "Next"),
        ("Search 6 databases and company reports", "Not started"),
        ("Screen the records (two reviewers)", "Not started"),
        ("Code the data and run the analysis", "Not started"),
        ("Fill the [TBD] values, final checks, submit", "Not started"),
    ]
    W, H = 13.0, 5.0
    fig, ax = canvas(W, H)
    per_row, bw, bh, gap = 5, 2.25, 1.25, 0.35
    x0 = (W - (per_row * bw + (per_row - 1) * gap)) / 2
    rows_y = [3.05, 0.95]
    pos = []
    for i, (label, st) in enumerate(steps):
        r, c = divmod(i, per_row)
        if r == 1:
            c = per_row - 1 - c  # snake: second row runs right to left
        x, y = x0 + c * (bw + gap), rows_y[r]
        pos.append((x, y))
        s = STATUS_STYLE[st]
        box(ax, x, y, bw, bh, fc=s["fc"], ec=s["ec"], lw=2.2 if st == "Next" else 1.4, ls=s["ls"])
        text(ax, x + 0.13, y + bh - 0.22, f"{i + 1}", size=13, color=s["tc"], weight="bold", ha="left")
        text(ax, x + bw - 0.13, y + bh - 0.22, st, size=9.5, color=s["tc"], ha="right")
        text(ax, x + bw / 2, y + 0.47, label, size=11, color=s["tc"], wrap=22)
    for i in range(len(steps) - 1):
        (xa, ya), (xb, yb) = pos[i], pos[i + 1]
        if ya == yb and xb > xa:
            arrow(ax, xa + bw + 0.03, ya + bh / 2, xb - 0.03, yb + bh / 2)
        elif ya == yb:
            arrow(ax, xa - 0.03, ya + bh / 2, xb + bw + 0.03, yb + bh / 2)
        else:
            arrow(ax, xa + bw / 2, ya - 0.03, xb + bw / 2, yb + bh + 0.03)
    # "we are here" marker between step 4 and 5
    xm = pos[3][0] + bw + gap / 2
    ax.plot([xm, xm], [rows_y[0] - 0.12, rows_y[0] + bh + 0.12], color=ORANGE, lw=2.4)
    text(ax, xm, rows_y[0] + bh + 0.38, "we are here", size=12, color=ORANGE, weight="bold")
    # legend
    lx = x0
    for st, s in STATUS_STYLE.items():
        box(ax, lx, 0.25, 0.42, 0.28, fc=s["fc"], ec=s["ec"], lw=2.2 if st == "Next" else 1.2, ls=s["ls"], r=0.04)
        text(ax, lx + 0.55, 0.39, st, size=10.5, color=INK2, ha="left")
        lx += 2.0
    fig.savefig(os.path.join(OUT, "fig_c_roadmap.png"), dpi=DPI)
    plt.close(fig)


# --------------------------------------------------------------------------- 4. how the project fits together
def fig_structure():
    W, H = 13.0, 5.5
    fig, ax = canvas(W, H)

    def node(x, y, w, h, title, sub, fc="white", ec=LINE, bold_ec=False):
        box(ax, x, y, w, h, fc=fc, ec=ec, lw=2.0 if bold_ec else 1.3)
        text(ax, x + w / 2, y + h - 0.28, title, size=11.5, weight="bold")
        text(ax, x + w / 2, y + h - 0.52, sub, size=10, color=INK2, wrap=40 if w > 4 else 32, va="top")

    text(ax, 0.2, 5.25, "A · Paper and checks (working now)", size=12.5, weight="bold", ha="left", color=BLUE_DARK)
    node(0.2, 3.75, 3.0, 1.2, "comparison/data/", "one CSV per table and figure, plus claims_register.csv "
         "(51 numbers taken from other papers)")
    node(0.2, 2.45, 3.0, 1.0, "papers/", "downloaded sources, used to check those numbers")
    node(4.25, 2.85, 3.1, 1.6, "comparison.ipynb", "rebuilds every table and figure, then checks the Word paper "
         "against them", fc=BLUE_PALE, ec=BLUE_LIGHT, bold_ec=True)
    node(8.45, 3.75, 4.35, 1.2, "comparison/figures/ and tables/", "figures (PNG), all_tables.xlsx and the "
         "check results (pass / warning / fail)")
    node(8.45, 2.45, 4.35, 1.0, "Manuscript + Supplement (.docx)", "the 15-page paper and S1–S4")
    arrow(ax, 3.22, 4.3, 4.23, 3.95)
    arrow(ax, 3.22, 2.95, 4.23, 3.3)
    arrow(ax, 7.37, 3.95, 8.43, 4.3)
    ax.add_patch(FancyArrowPatch((8.43, 2.95), (7.37, 3.3), arrowstyle="<|-|>", mutation_scale=12, color=MUTED,
                                 lw=1.4))
    text(ax, 7.9, 2.72, "reads and checks", size=9.5, color=INK2)
    arrow(ax, 10.6, 3.73, 10.6, 3.47)
    text(ax, 10.75, 3.6, "pasted into the paper", size=9.5, color=INK2, ha="left")

    ax.plot([0.2, W - 0.2], [2.15, 2.15], color=LINE, lw=1, ls=(0, (4, 3)))
    text(ax, 0.2, 1.85, "B · Results (after the data are coded)", size=12.5, weight="bold", ha="left",
         color=BLUE_DARK)
    node(0.2, 0.2, 3.0, 1.3, "templates/  →  coded_data/", "blank coding sheets that the two reviewers fill in")
    node(4.25, 0.2, 3.1, 1.3, "main_analysis.py", "RQ1–RQ5, PRISMA counts and reliability (tested on fake data)",
         fc=BLUE_PALE, ec=BLUE_LIGHT, bold_ec=True)
    node(8.45, 0.2, 4.35, 1.3, "results/  →  paper", "RESULTS.md, tables and figures that fill the [TBD] "
         "values and the S4 result shells")
    arrow(ax, 3.22, 0.85, 4.23, 0.85)
    arrow(ax, 7.37, 0.85, 8.43, 0.85)
    fig.savefig(os.path.join(OUT, "fig_d_structure.png"), dpi=DPI)
    plt.close(fig)


if __name__ == "__main__":
    c = counts()
    print(c)
    fig_idea()
    fig_progress(c)
    fig_roadmap()
    fig_structure()
    print("written to", OUT)
