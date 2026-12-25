"""Slices Turbine V4.152 (test_module2.3mf) both ways and compares print time and filament.

- Non-planar: test_module2.3mf exactly as configured, sliced with Unlayered Slicer 0.1.7.
- Planar: a copy with non-planar off, layer rotation and cut planes removed, and the team's baseline
  supports switched on (tree(auto), 50 deg), sliced with Bambu Studio 02.08.02.60.
Same part, printer profile, filament and 10 % crosshatch infill in both.

The original .3mf is only read. Working copies and G-code go to a temporary folder; the summary is
written to 05_test_data_and_analysis/derived/turbine_v4_152_planar_vs_nonplanar.csv.

Run from the repository root:  python 05_test_data_and_analysis/scripts/slice_turbine_planar_vs_nonplanar.py
"""
import csv
import json
import os
import re
import subprocess
import tempfile
import zipfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SOURCE = os.path.join(ROOT, "test_module2.3mf")
OUT_CSV = os.path.join(ROOT, "05_test_data_and_analysis", "derived", "turbine_v4_152_planar_vs_nonplanar.csv")
BAMBU = r"C:\Program Files\Bambu Studio\bambu-studio.exe"
UNLAYERED = os.path.expandvars(r"%LOCALAPPDATA%\Programs\Unlayered Slicer\unlayered-slicer.exe")
FILAMENT_AREA_MM2 = 3.14159 * (1.75 / 2) ** 2
DENSITY = 1.25  # g/cm3, PETG, from the project
COST_PER_KG = 24.99  # from test_module2.3mf


def make_planar_copy(src, dst):
    with zipfile.ZipFile(src) as zin, zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "Metadata/project_settings.config":
                cfg = json.loads(data)
                cfg.update(enable_nonplanar="0", enable_support="1", support_type="tree(auto)", support_threshold_angle="50")
                data = json.dumps(cfg, indent=4).encode()
            elif item.filename == "Metadata/model_settings.config":
                data = re.sub(rb'<metadata key="layer_rotation_[bc]" value="[^"]*"/>', b"", data)
            elif item.filename == "Metadata/cut_planes.xml":
                continue
            zout.writestr(item, data)


def slice_with(exe, project, outdir):
    os.makedirs(outdir, exist_ok=True)
    subprocess.run([exe, "--slice", "0", "--outputdir", outdir, project], check=True, timeout=1800)
    return os.path.join(outdir, "plate_1.gcode")


def analyse(gcode):
    text = open(gcode, encoding="utf-8", errors="replace").read()
    seconds = None
    m = re.search(r"total estimated time: (?:(\d+)h )?(?:(\d+)m )?(\d+)s", text)
    if m:
        h, mi, s = (int(x or 0) for x in m.groups())
        seconds = h * 3600 + mi * 60 + s
    layers = int(re.search(r"total layer number: (\d+)", text).group(1))
    feature, extruded = None, {}
    started = False
    for line in text.splitlines():
        if line.startswith("; CHANGE_LAYER"):
            started = True
        fm = re.match(r"; FEATURE: (.*)", line)
        if fm:
            feature = fm.group(1).strip()
        if started and line.startswith(("G1", "G2", "G3")):
            cmd = line.split(";")[0]
            em = re.search(r"E([-\d.]+)", cmd)
            if em and float(em.group(1)) > 0 and re.search(r"[XY][-\d.]", cmd):
                extruded[feature] = extruded.get(feature, 0) + float(em.group(1))
    grams = lambda mm: mm * FILAMENT_AREA_MM2 / 1000 * DENSITY
    total_g = grams(sum(extruded.values()))
    support_g = grams(sum(v for k, v in extruded.items() if k and k.startswith("Support")))
    rotations = len(re.findall(r"^G[0-3] [^;\n]*\b[AB]-?\d", text, re.M))
    return {"layers": layers, "time_s": seconds, "filament_g": round(total_g, 2),
            "support_g": round(support_g, 2), "cost": round(total_g / 1000 * COST_PER_KG, 2),
            "rotary_axis_moves": rotations}


if __name__ == "__main__":
    work = tempfile.mkdtemp(prefix="turbine_slice_")
    nonplanar_3mf = os.path.join(work, "turbine_nonplanar.3mf")
    planar_3mf = os.path.join(work, "turbine_planar.3mf")
    with open(SOURCE, "rb") as f, open(nonplanar_3mf, "wb") as g:
        g.write(f.read())
    make_planar_copy(SOURCE, planar_3mf)
    rows = []
    for method, exe, project in (("planar (Bambu Studio, tree supports 50 deg)", BAMBU, planar_3mf),
                                 ("non-planar (Unlayered, as configured)", UNLAYERED, nonplanar_3mf)):
        result = analyse(slice_with(exe, project, os.path.join(work, method.split()[0])))
        rows.append({"method": method, **result})
        print(method, result)
    with open(OUT_CSV, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print("G-code kept in", work)
