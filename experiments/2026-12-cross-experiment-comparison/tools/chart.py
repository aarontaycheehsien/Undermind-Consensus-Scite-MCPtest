"""Small-multiples chart of the cross-experiment metrics (analysis/metrics.csv).
Row 1: relative recall@k; row 2: precision@k; one column per topic. Each run is drawn only up to
its own list length, so no curve is penalised for empty positions. Writes analysis/comparison_chart.png.
Needs matplotlib. Run: python3 -I tools/chart.py
"""
import csv
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parents[1]
rows = list(csv.DictReader(open(HERE / "analysis/metrics.csv", encoding="utf-8")))
TOPICS = ["Screening", "Boolean search", "Library WTP", "OpenAlex for SRs"]
TITLES = {"Screening": "LLM title/abstract screening", "Boolean search": "LLM Boolean search strategies",
          "Library WTP": "WTP for academic library services", "OpenAlex for SRs": "OpenAlex alone for SRs"}
# validated categorical slots 1-3 (reference palette); marker shape and line style give a second encoding
RUNS = [("D1", "Undermind", "#257de0", "o", "-"),
        ("D2", "Consensus ranked table", "#f47230", "s", "-"),
        ("D2c", "Consensus table + cited-only", "#00b894", "^", (0, (4, 2)))]
INK, INK2, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.edgecolor": AXIS,
                     "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2})
fig, axes = plt.subplots(2, 4, figsize=(15, 7.6), sharey="row")
for c, topic in enumerate(TOPICS):
    pool = next(int(r["relevant_in_pool"]) for r in rows if r["topic"] == topic and r["run"] == "D1")
    for r_i, (metric, ylabel) in enumerate((("R", "Relative recall@k"), ("P", "Precision@k"))):
        ax = axes[r_i, c]
        ends = []
        for run, label, colour, marker, ls in RUNS:
            pts = sorted((int(r["k"]), float(r[metric])) for r in rows
                         if r["topic"] == topic and r["run"] == run and int(r["k"]) <= int(r["list_length"]))
            xs, ys = zip(*pts)
            # the ranked table is drawn wider underneath, so it stays visible where the dashed
            # table + cited-only line runs over it
            lw, z, ms = (4.5, 2, 8) if run == "D2" else (2, 3, 6)
            ax.plot(xs, ys, color=colour, lw=lw, ls=ls, marker=marker, ms=ms, mec="white", mew=1.2,
                    label=label, zorder=z)
            ends.append([xs[-1], ys[-1], ys[-1]])
        # end labels: keep them at least 0.055 apart vertically when their x positions are close
        span = ax.get_xlim()[1] if False else max(e[0] for e in ends)
        ends.sort(key=lambda e: e[1])
        for i in range(1, len(ends)):
            for j in range(i):
                if abs(ends[i][0] - ends[j][0]) < 0.12 * span and ends[i][2] - ends[j][2] < 0.055:
                    ends[i][2] = ends[j][2] + 0.055
        for x, y, ly in ends:
            ax.annotate(f"{y:.2f}", (x, y), xytext=(x + 0.02 * span, min(ly, 1.03)), textcoords="data",
                        va="center", fontsize=8, color=INK,
                        arrowprops=dict(arrowstyle="-", color=AXIS, lw=0.6) if abs(ly - y) > 0.01 else None)
        ax.set_ylim(0, 1.05)
        ax.grid(True, color=GRID, lw=0.8); ax.set_axisbelow(True)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        if c == 0:
            ax.set_ylabel(ylabel)
        if r_i == 0:
            ax.set_title(f"{TITLES[topic]}\n{pool} relevant works in pool", fontsize=10, color=INK, loc="left")
        else:
            ax.set_xlabel("k (positions read)")
        xmax = max(int(r["list_length"]) for r in rows if r["topic"] == topic)
        ax.set_xlim(0, xmax * 1.15)
handles, labels = axes[0, 0].get_legend_handles_labels()
fig.legend(handles, labels, loc="upper left", bbox_to_anchor=(0.01, 0.905), ncol=3, frameon=False, fontsize=9)
fig.suptitle("Undermind deep search vs Consensus deep research (max effort), four topics",
             x=0.01, ha="left", fontsize=13, color=INK, y=0.995)
fig.text(0.01, 0.958, va="top", s= "Each line stops at the end of its own list; the number is its value there. "
         "Recall is relative to the relevant works both services found between them. Provisional LLM judgements.\n"
         "The wide orange line sits under the dashed green one; where only a green dash on orange shows, the two Consensus lists score the same.",
         fontsize=8.5, color=INK2)
fig.tight_layout(rect=(0, 0, 1, 0.875))
fig.savefig(HERE / "analysis/comparison_chart.png", dpi=200, facecolor="white")
print("written")
