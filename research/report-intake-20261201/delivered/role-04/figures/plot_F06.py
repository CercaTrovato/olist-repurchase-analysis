"""Redraw Figure F06 from the two supplied aggregate tables."""
from pathlib import Path
import csv

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator

here = Path(__file__).resolve().parent
def read_rows(name):
    with (here.parent / "data" / name).open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))

global_rows = {row["method"]: row for row in read_rows("r3-group-methods.csv")
               if float(row["top_fraction"]) == 0.1}
fixed = {row["Model"]: row for row in read_rows("fixed-long79.csv")}
methods = [
    ("Global weighted", "F0_global_weighted", "F0 Weighted (Main)"),
    ("With cluster label", "B_global_with_cluster", "B +Cluster_id"),
    ("Segmented", "C_segmented_group2_global_fallback", "C Segmented Fallback"),
]
fig, axes = plt.subplots(2, 1, figsize=(6.3, 3.8), layout="constrained")
for ax, title, xlabel in zip(axes, ["(a) Places in the global list", "(b) Repeat buyers among 79 selected within the segment"],
                              ["Customers selected", "Repeat buyers"]):
    ax.set_title(title, loc="left", fontsize=11)
    ax.set_xlabel(xlabel, fontsize=10)
    ax.set_yticks(range(3), [m[0] for m in methods], fontsize=10)
    ax.invert_yaxis()
    ax.spines[["right", "top", "left"]].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.xaxis.set_major_locator(MaxNLocator(integer=True))
for i, (_, key, fixed_key) in enumerate(methods):
    row = global_rows[key]
    seats, hits = int(row["cluster_1_selected"]), int(row["cluster_1_hits"])
    within = int(fixed[fixed_key]["Hits"])
    color = ["#294F73", "#44786F", "#946139"][i]
    for ax, x, note, off in [(axes[0], seats, f"{seats} ({hits} hits)", 8),
                              (axes[1], within, str(within), .05)]:
        ax.barh(i, x, color=color, height=.55)
        ax.text(x + off, i, note, va="center", fontsize=10)
axes[0].set_xlim(0, 700)
axes[1].set_xlim(0, 2.45)
axes[1].set_xticks([0, 1, 2])
for extension in ("png", "svg", "pdf"):
    fig.savefig(here / f"F06.{extension}", dpi=300)
