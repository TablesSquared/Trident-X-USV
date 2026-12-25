"""Draws the result charts in analysis/charts/ from the CSV files in analysis/data/.

Run from the repository root:  python analysis/plot_results.py   (needs matplotlib)
"""
import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
OUT = HERE / "charts"
OUT.mkdir(exist_ok=True)
BLUE, LIGHT, GREY, RED = "#1c60d6", "#a9c4f0", "#a0a6ae", "#c0392b"
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.titleweight": "bold", "axes.titlesize": 12, "axes.titlelocation": "left"})


def rows(name):
    with open(HERE / "data" / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def nose_tips():
    data = rows("nose_tip_cfd_drag_summary.csv")
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2), width_ratios=[7, 4], sharex=True)
    for ax, batch, title in ((axes[0], "batch2", "All seven profiles (batch 2)"),
                             (axes[1], "supertest", "Finest mesh, top three")):
        sel = sorted((r for r in data if r["batch"] == batch), key=lambda r: -float(r["drag_N"]))
        names = [r["tip_profile"].replace(" (Von Karman)", "") for r in sel]
        bars = ax.barh(names, [float(r["drag_N"]) for r in sel],
                       color=[BLUE if "Haack" in n else GREY for n in names], height=0.65)
        ax.bar_label(bars, fmt="%.2f", padding=4)
        ax.set(title=title, xlabel="Pressure drag at 1 m/s (N)", xlim=(0, 5))
    fig.tight_layout(w_pad=2)
    fig.savefig(OUT / "nose_tip_drag.png", dpi=160)


def buoyancy():
    sel = [r for r in rows("buoyancy_margin_by_hull_version.csv") if r["payload_case"] == "2 moorings"]
    fig, ax = plt.subplots(figsize=(8, 4.2))
    for key, off, colour, label in (("net_min_kg", -0.19, BLUE, "Lower volume estimate (design case)"),
                                    ("net_max_kg", 0.19, LIGHT, "Upper volume estimate")):
        bars = ax.bar([i + off for i in range(len(sel))], [float(r[key]) for r in sel], 0.36, color=colour, label=label)
        ax.bar_label(bars, fmt="%+.2f", padding=3)
    ax.axhline(0, color="black", lw=1)
    ax.set_xticks(range(len(sel)), [f"Hull {r['version']}" for r in sel])
    ax.set(title="Calculated buoyancy margin carrying two moorings", ylabel="Net margin (kg)", ylim=(-0.7, 1.9))
    ax.legend(frameon=False, loc="upper left")
    fig.tight_layout()
    fig.savefig(OUT / "buoyancy_margin.png", dpi=160)


def printing():
    sel = rows("printing_method_comparison.csv")
    names = ["V4.152 planar,\nauto supports", "V4.152 non-planar,\nno supports",
             "V5.3.2 half,\nauto supports", "V5.3.2 half,\ncustom support"]
    fig, axes = plt.subplots(1, 3, figsize=(12, 3.8), sharey=True)
    for ax, vals, title, fmt in (
            (axes[0], [float(r["filament_g"]) for r in sel], "Filament (g)", "%.1f"),
            (axes[1], [float(r["support_g"]) for r in sel], "of which support (g)", "%.1f"),
            (axes[2], [float(r["time_s"]) / 3600 for r in sel], "Print time (h)", "%.2f")):
        bars = ax.barh(names, vals, color=[GREY, GREY, GREY, BLUE], height=0.6)
        ax.bar_label(bars, fmt=fmt, padding=4)
        ax.set_title(title)
        ax.set_xlim(0, max(vals) * 1.25)
    axes[0].invert_yaxis()
    fig.tight_layout()
    fig.savefig(OUT / "printing_methods.png", dpi=160)


def scoring():
    data = [(int(r["moorings"]), int(r["berthed_robots"]), int(r["hex_links_needed"]))
            for r in rows("hex_links_needed_for_46_points.csv")]
    fig, ax = plt.subplots(figsize=(8, 4.2))
    for b, colour in enumerate((LIGHT, "#5f8fe3", "#123f8f")):
        sel = [(m, n) for m, bb, n in data if bb == b]
        bars = ax.bar([m + (b - 1) * 0.27 for m, _ in sel], [n for _, n in sel], 0.26, color=colour, label=str(b))
        ax.bar_label(bars, padding=2, fontsize=9)
    ax.axhline(28, color=RED, lw=1, ls="--")
    ax.text(3.45, 29, "28 available per colour", color=RED, ha="right", fontsize=9)
    ax.set_xticks(range(4))
    ax.set(title="Hex Links needed to reach 46 points", xlabel="Moorings scored", ylabel="Hex Links", ylim=(0, 54))
    ax.legend(title="Berthed robots", frameon=False, ncol=3, loc="upper right")
    fig.tight_layout()
    fig.savefig(OUT / "scoring_hex_links.png", dpi=160)


for draw in (nose_tips, buoyancy, printing, scoring):
    draw()
print("saved", *sorted(p.name for p in OUT.glob("*.png")))
