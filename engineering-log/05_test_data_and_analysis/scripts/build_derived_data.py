"""Builds the derived datasets and plots used in the documentation.

Reads the original files (never modifies them) and writes into
05_test_data_and_analysis/derived/ and 07_figures_and_diagrams/plots/.

Run from the repository root:  python 05_test_data_and_analysis/scripts/build_derived_data.py
Requires: matplotlib, openpyxl.
"""
import csv
import glob
import os
import re

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import openpyxl

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
CFD_DIR = os.path.join(ROOT, "DifferentTipsTEST", "ExcelStats")
DERIVED = os.path.join(ROOT, "05_test_data_and_analysis", "derived")
PLOTS = os.path.join(ROOT, "07_figures_and_diagrams", "plots")
os.makedirs(DERIVED, exist_ok=True)
os.makedirs(PLOTS, exist_ok=True)

DYNE_TO_N = 1e-5
TIP_BOUNDARIES = (8, 11)

# Batch assignment follows trident-x-hehehehe-main/.../TipTestResults.md.
# "batch2" = older mesh (all 7 tips), "supertest" = finest mesh, "batch1_invalid" = wrong inlet.
CFD_FILES = {
    "Cone-HaackResults.csv": ("Cone", "batch2"),
    "EllipitalHaackResults.csv": ("Elliptical", "batch1_invalid"),
    "EllipitalHaackResults2.csv": ("Elliptical", "batch2"),
    "LDHaack-HaackResults.csv": ("LD-Haack (Von Karman)", "batch1_invalid"),
    "LDHaack-HaackResults2.csv": ("LD-Haack (Von Karman)", "batch2"),
    "LDHaack-Haack-SUPERTEST.csv": ("LD-Haack (Von Karman)", "supertest"),
    "LVHaack-HaackResults.csv": ("LV-Haack", "batch2"),
    "LVHaack-HaackResults-SUPERTEST.csv": ("LV-Haack", "supertest"),
    "Parabolic-HaackResults.csv": ("Parabolic", "batch2"),
    "Tangent-HaackResults.csv": ("Tangent-Haack", "batch2"),
    "Tangent-HaackResults-SUPERTEST.csv": ("Tangent-Haack", "supertest"),
    "TangentOgive-HaackResults.csv": ("Tangent ogive", "batch2"),
}


def parse_wall_calculator(path):
    """Returns {boundary_id: {"area": cm2, "p": dyne/cm2, "fx": dyne, "fz": dyne}}."""
    text = open(path, encoding="utf-8", errors="replace").read()
    out = {}
    for block in re.split(r"BOUNDARY ID,\s*", text)[1:]:
        bid = int(block.split()[0].strip(","))

        def num(label):
            return float(re.search(label + r",\s*([-\d.e+]+)", block).group(1))

        out[bid] = {"area": num("Area"), "p": num(r"Avg\. Pressure"), "fx": num("sum FX"), "fz": num("sum FZ")}
    return out


def build_cfd():
    rows = []
    for name in sorted(CFD_FILES):
        tip, batch = CFD_FILES[name]
        b = parse_wall_calculator(os.path.join(CFD_DIR, name))
        drag = abs(sum(v["fz"] for v in b.values()))
        tip_drag = abs(sum(b[i]["fz"] for i in TIP_BOUNDARIES))
        rows.append({
            "source_file": name, "tip_profile": tip, "batch": batch,
            "drag_dyne": round(drag), "drag_N": round(drag * DYNE_TO_N, 3),
            "tip_surface_drag_N": round(tip_drag * DYNE_TO_N, 3),
            "tip_share_pct": round(100 * tip_drag / drag, 1) if drag else "",
            "residual_fx_N": round(sum(v["fx"] for v in b.values()) * DYNE_TO_N, 4),
        })
    with open(os.path.join(DERIVED, "nose_tip_cfd_drag_summary.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2), gridspec_kw={"width_ratios": [7, 3]})
    for ax, batch, title in ((axes[0], "batch2", "Batch 2 (older mesh), all 7 tips"),
                             (axes[1], "supertest", "SUPERTEST (finest mesh)")):
        sel = sorted((r for r in rows if r["batch"] == batch), key=lambda r: r["drag_N"])
        ax.bar([r["tip_profile"].replace(" (Von Karman)", "") for r in sel], [r["drag_N"] for r in sel],
               color=["#2a6f97" if "Haack" in r["tip_profile"] else "#9aa5b1" for r in sel])
        for i, r in enumerate(sel):
            ax.text(i, r["drag_N"] + 0.05, f'{r["drag_N"]:.2f}', ha="center", fontsize=8)
        ax.set_title(title, fontsize=10)
        ax.set_ylim(0, 4.8)
        ax.set_ylabel("Pressure drag |ΣFz| (N)")
        ax.tick_params(axis="x", rotation=30, labelsize=8)
    fig.suptitle("Figure 1.2-1  Nose-tip drag, Autodesk CFD, water inlet 1 m/s. Batches are not comparable.", fontsize=10)
    fig.tight_layout()
    fig.savefig(os.path.join(PLOTS, "cfd_nose_tip_drag_comparison.png"), dpi=150)
    plt.close(fig)
    return rows


# --- Buoyancy ------------------------------------------------------------------------------
# Team decisions 2026-10-30: two moorings = 0.8 kg total; robot carries one battery;
# beacon payload = 0.349 kg beacon + 0.132 kg battery allowance = 0.481 kg;
# beacon and moorings are never carried together.
MOORINGS_KG = 0.8
BEACON_KG = 0.349 + 0.132


def build_buoyancy():
    ws = openpyxl.load_workbook(os.path.join(ROOT, "WeightsData.xlsx"), data_only=True)["Sheet2"]
    rows = []
    for r in range(4, 7):
        v = lambda c: ws[f"{c}{r}"].value or 0
        base_load = v("V") - v("L") - v("N") / 2  # remove workbook moorings and the 2nd battery
        for case, payload in (("2 moorings", MOORINGS_KG), ("beacon incl. battery", BEACON_KG)):
            load = base_load + payload
            rows.append({
                "version": v("C"), "payload_case": case,
                "upward_min_kg": round(v("I"), 3), "upward_max_kg": round(v("J"), 3),
                "hull_mass_kg": round(v("K"), 3), "total_load_kg": round(load, 3),
                "net_min_kg": round(v("I") - v("K") - load, 3), "net_max_kg": round(v("J") - v("K") - load, 3),
            })
    with open(os.path.join(DERIVED, "buoyancy_margin_by_hull_version.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    fig, ax = plt.subplots(figsize=(8, 4.2))
    moor = [r for r in rows if r["payload_case"] == "2 moorings"]
    x = range(len(moor))
    ax.bar([i - 0.2 for i in x], [r["net_min_kg"] for r in moor], 0.4, label="Net upward, min volume", color="#2a6f97")
    ax.bar([i + 0.2 for i in x], [r["net_max_kg"] for r in moor], 0.4, label="Net upward, max volume", color="#9ecae1")
    for i, r in enumerate(moor):
        ax.text(i - 0.2, r["net_min_kg"] + (0.04 if r["net_min_kg"] >= 0 else -0.1), f'{r["net_min_kg"]:+.2f}', ha="center", fontsize=8)
        ax.text(i + 0.2, r["net_max_kg"] + 0.04, f'{r["net_max_kg"]:+.2f}', ha="center", fontsize=8)
    ax.axhline(0, color="black", lw=0.8)
    ax.set_xticks(list(x), [r["version"] for r in moor])
    ax.set_ylabel("Net upward force (kg)")
    ax.set_xlabel("Hull version (WeightsData.xlsx, Sheet2)")
    ax.set_title("Figure 1.6-1  Buoyancy margin, worst case: 2 moorings (0.8 kg) on board", fontsize=10)
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(os.path.join(PLOTS, "buoyancy_margin_by_hull_version.png"), dpi=150)
    plt.close(fig)
    return rows


# --- Scoring -------------------------------------------------------------------------------
def build_scoring():
    combos = [(m, h, b, 10 * m + h + 5 * b) for m in range(4) for h in range(57) for b in range(3)]
    with open(os.path.join(DERIVED, "driver_period_score_combinations.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["moorings", "hex_links", "berthed_robots", "match_score"])
        w.writerows(combos)

    # Hex Links needed to reach 46 for each mooring / berthing combination.
    need = [(m, b, max(0, 46 - 10 * m - 5 * b)) for m in range(4) for b in range(3)]

    fig, ax = plt.subplots(figsize=(8, 4.2))
    colours = ["#9ecae1", "#4292c6", "#08519c"]
    for b in range(3):
        vals = [n for (m, bb, n) in need if bb == b]
        xs = [m + (b - 1) * 0.27 for m in range(4)]
        ax.bar(xs, vals, 0.27, color=colours[b], label=f"{b} robot(s) Berthed")
        for x, v in zip(xs, vals):
            ax.text(x, v + 0.6, str(v), ha="center", fontsize=8)
    ax.axhline(28, color="#c0392b", lw=1, ls="--")
    ax.text(3.45, 29, "28 Hex Links start\nin each colour", color="#c0392b", fontsize=7, ha="right")
    ax.set_xticks(range(4), [f"{m} Moorings\n({10 * m} pts)" for m in range(4)])
    ax.set_ylabel("Hex Links needed (1 pt each)")
    ax.set_title("Figure 3.3-1  Hex Links needed to reach 46 points in the Driver Controlled Period", fontsize=10)
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(os.path.join(PLOTS, "scoring_hex_links_needed_for_46_points.png"), dpi=150)
    plt.close(fig)
    with open(os.path.join(DERIVED, "hex_links_needed_for_46_points.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["moorings", "berthed_robots", "hex_links_needed"])
        w.writerows(need)
    return combos, need


def build_turbine_slice_plot():
    """Plots the output of slice_turbine_planar_vs_nonplanar.py, if it has been run."""
    path = os.path.join(DERIVED, "turbine_v4_152_planar_vs_nonplanar.csv")
    if not os.path.exists(path):
        return
    rows = list(csv.DictReader(open(path)))
    labels = ["Planar\n(tree supports)", "Non-planar\n(Unlayered)"]
    hours = [int(r["time_s"]) / 3600 for r in rows]
    grams = [float(r["filament_g"]) for r in rows]
    support = [float(r["support_g"]) for r in rows]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.8))
    a1.bar(labels, hours, color=["#9aa5b1", "#2a6f97"])
    for i, h in enumerate(hours):
        a1.text(i, h + 0.05, f"{int(h)} h {round(h % 1 * 60)} min", ha="center", fontsize=8)
    a1.set_ylabel("Estimated print time (h)")
    a2.bar(labels, [g - s for g, s in zip(grams, support)], color=["#9aa5b1", "#2a6f97"], label="Part")
    a2.bar(labels, support, bottom=[g - s for g, s in zip(grams, support)], color="#e0a458", label="Support")
    for i, g in enumerate(grams):
        a2.text(i, g + 1, f"{g:.1f} g", ha="center", fontsize=8)
    a2.set_ylabel("Filament (g, PETG)")
    a2.legend(fontsize=8)
    fig.suptitle("Figure 1.5-4  Turbine V4.152 sliced both ways (slicer estimates; non-planar printing found unreliable)", fontsize=9)
    fig.tight_layout()
    fig.savefig(os.path.join(PLOTS, "turbine_planar_vs_nonplanar.png"), dpi=150)
    plt.close(fig)


def build_print_method_comparison():
    """Three printing approaches, from slicer runs on copies of the team's projects (30 Oct 2026).

    Two parts were used because each approach exists in the team files for a different turbine version:
    - Turbine V4.152 (test_module2.3mf): normal supports vs Unlayered (slice_turbine_planar_vs_nonplanar.py).
    - Turbine V5.3.2_B half (FullBoatAssembly_2026-10-30_2217.3mf): plate 4 (normal supports, no custom support)
      vs plate 1 (custom premade support; plate total of two halves divided by two).
    """
    rows = [
        # approach, part, filament_g, support_g, time_s, outcome
        ("Normal slicer, normal supports", "Turbine V4.152", 87.44, 15.20, 13339, "Printable baseline"),
        ("Unlayered slicer, no supports", "Turbine V4.152", 74.29, 0.0, 14941, "Unreliable: not adopted"),
        ("Normal slicer, normal supports", "Turbine V5.3.2_B half", 84.2, 4.0, 11839, "Printable"),
        ("Normal slicer, custom premade support", "Turbine V5.3.2_B half", 84.6, 1.0, 22276 / 2, "Adopted"),
    ]
    with open(os.path.join(DERIVED, "printing_method_comparison.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["approach", "part", "filament_g", "support_g", "support_pct", "time_s", "outcome"])
        for a, p, g, s, t, o in rows:
            w.writerow([a, p, g, s, round(100 * s / g, 1), round(t), o])

    fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.2), gridspec_kw={"width_ratios": [1, 1]})
    colours = {"Normal slicer, normal supports": "#9aa5b1", "Unlayered slicer, no supports": "#2a6f97",
               "Normal slicer, custom premade support": "#B5651D"}
    for ax, part in zip(axes, ("Turbine V4.152", "Turbine V5.3.2_B half")):
        sel = [r for r in rows if r[1] == part]
        labels = [r[0].replace("Normal slicer, ", "Normal slicer,\n").replace("Unlayered slicer, ", "Unlayered,\n") for r in sel]
        part_g = [r[2] - r[3] for r in sel]
        sup_g = [r[3] for r in sel]
        ax.bar(labels, part_g, color=[colours[r[0]] for r in sel], label="Part")
        ax.bar(labels, sup_g, bottom=part_g, color="#e0a458", label="Slicer support")
        for i, r in enumerate(sel):
            h, m = divmod(round(r[4] / 60), 60)
            ax.text(i, r[2] + 1.5, f"{r[2]:.1f} g\n{h} h {m:02d} min\nsupport {r[3]:.1f} g", ha="center", fontsize=7.5)
            if r[5].startswith("Unreliable"):
                ax.text(i, r[2] / 2, "UNRELIABLE\n(not adopted)", ha="center", va="center", fontsize=8, color="white", weight="bold")
            if r[5] == "Adopted":
                ax.text(i, r[2] / 2, "ADOPTED", ha="center", va="center", fontsize=8, color="white", weight="bold")
        ax.set_ylim(0, 112)
        ax.set_title(part, fontsize=9.5)
        ax.set_ylabel("Filament (g, PETG)")
        ax.tick_params(axis="x", labelsize=7.5)
        ax.legend(fontsize=7, loc="lower right")
    fig.suptitle("Figure 1.5-6  Three printing approaches (slicer estimates; each panel compares the same part)", fontsize=9.5)
    fig.tight_layout()
    fig.savefig(os.path.join(PLOTS, "printing_method_comparison.png"), dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    build_print_method_comparison()
    build_turbine_slice_plot()
    cfd = build_cfd()
    buoy = build_buoyancy()
    combos, need = build_scoring()
    print(f"CFD rows: {len(cfd)}; buoyancy rows: {len(buoy)}; score combinations: {len(combos)}")
    for r in buoy:
        print(r)
    print("combos >= 46:", sum(c[3] >= 46 for c in combos))
