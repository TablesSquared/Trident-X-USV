"""Chart versions for the 3-page engineering summary: no embedded title (the Word caption carries it) and drawn at
the size they are printed, so the text stays readable. Reads the CSVs written by build_derived_data.py.

Output: 07_figures_and_diagrams/plots/summary/{cfd_nose_tip_drag, hex_links_needed_for_46_points}.png
Run from the repository root:  python 05_test_data_and_analysis/scripts/build_summary_charts.py
"""
import csv
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DERIVED = os.path.join(ROOT, "05_test_data_and_analysis", "derived")
OUT = os.path.join(ROOT, "07_figures_and_diagrams", "plots", "summary")
CM = 1 / 2.54

plt.rcParams.update({"font.family": "Calibri", "font.size": 7.5, "axes.spines.top": False, "axes.spines.right": False})


def cfd_drag(width_cm=12.5, height_cm=4.77):
    with open(os.path.join(DERIVED, "nose_tip_cfd_drag_summary.csv"), newline="") as f:
        rows = [r for r in csv.DictReader(f)]
    fig, axes = plt.subplots(1, 2, figsize=(width_cm * CM, height_cm * CM), gridspec_kw={"width_ratios": [7, 3]})
    for ax, batch, title in ((axes[0], "batch2", "Batch 2 (older mesh): all 7 tips"),
                             (axes[1], "supertest", "SUPERTEST (finest mesh)")):
        sel = sorted((r for r in rows if r["batch"] == batch), key=lambda r: float(r["drag_N"]))
        names = [r["tip_profile"].replace(" (Von Karman)", "").replace("Tangent ", "Tan. ") for r in sel]
        vals = [float(r["drag_N"]) for r in sel]
        ax.bar(names, vals, color=["#2a6f97" if "Haack" in r["tip_profile"] else "#9aa5b1" for r in sel], width=0.7)
        for i, v in enumerate(vals):
            ax.text(i, v + 0.08, f"{v:.2f}", ha="center", fontsize=6.5)
        ax.set_title(title, fontsize=7.5, pad=3)
        ax.set_ylim(0, 4.9)
        ax.tick_params(axis="x", rotation=30, labelsize=6.5, pad=1)
        ax.tick_params(axis="y", labelsize=6.5)
        for lab in ax.get_xticklabels():
            lab.set_ha("right")
    axes[0].set_ylabel("Pressure drag (N)")
    fig.tight_layout(pad=0.3, w_pad=1.0)
    fig.savefig(os.path.join(OUT, "cfd_nose_tip_drag.png"), dpi=300)
    plt.close(fig)


def hex_links_needed(width_cm=7.55, height_cm=3.4):
    with open(os.path.join(DERIVED, "hex_links_needed_for_46_points.csv"), newline="") as f:
        need = [(int(r["moorings"]), int(r["berthed_robots"]), int(r["hex_links_needed"])) for r in csv.DictReader(f)]
    fig, ax = plt.subplots(figsize=(width_cm * CM, height_cm * CM))
    colours = ["#9ecae1", "#4292c6", "#08519c"]
    for b in range(3):
        vals = [n for (m, bb, n) in need if bb == b]
        xs = [m + (b - 1) * 0.27 for m in range(4)]
        ax.bar(xs, vals, 0.27, color=colours[b], label=f"{b}")
        for x, v in zip(xs, vals):
            ax.text(x, v + 0.8, str(v), ha="center", fontsize=6)
    ax.axhline(28, color="#c0392b", lw=0.8, ls="--")
    ax.text(3.5, 29.5, "28 per colour", color="#c0392b", fontsize=6.5, ha="right")
    ax.set_xticks(range(4), [f"{m} Moorings" if m != 1 else "1 Mooring" for m in range(4)], fontsize=6.5)
    ax.set_ylabel("Hex Links needed", fontsize=7)
    ax.set_ylim(0, 52)
    ax.tick_params(axis="y", labelsize=6.5)
    ax.legend(title="Berthed robots", fontsize=6.5, title_fontsize=6.5, ncol=3, frameon=False,
              loc="upper right", handlelength=1.0, columnspacing=0.8, borderpad=0.1)
    fig.tight_layout(pad=0.3)
    fig.savefig(os.path.join(OUT, "hex_links_needed_for_46_points.png"), dpi=300)
    plt.close(fig)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    cfd_drag()
    hex_links_needed()
    print("saved", OUT)
