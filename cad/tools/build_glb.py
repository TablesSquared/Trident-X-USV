"""Builds the web GLB from the meshes written by export_coloured_model.ps1.

usage: python cad/tools/build_glb.py <mesh folder> [target triangles]
needs: numpy, trimesh, fast-simplification
"""
import json
import sys
from fnmatch import fnmatchcase
from pathlib import Path

import fast_simplification
import numpy as np
import trimesh

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "export" / "Trident-X.glb"
mesh_dir = Path(sys.argv[1])
target = int(sys.argv[2]) if len(sys.argv) > 2 else 250_000

palette = json.loads((HERE / "palette.json").read_text())
index = json.loads((mesh_dir / "index.json").read_text(encoding="utf-8"))
total = sum(e["tris"] for e in index)


def srgb_to_linear(rgb):
    c = np.array(rgb) / 255
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def load(entry):
    raw = (mesh_dir / entry["file"]).read_bytes()
    n = entry["verts"] * 3
    v = np.frombuffer(raw, "<f4", n).reshape(-1, 3)
    f = np.frombuffer(raw, "<i4", offset=4 * n).reshape(-1, 3)
    # [cheesecake] Inventor may number vertices from 1
    if f.max() == len(v):
        f = f - 1
    assert 0 <= f.min() and f.max() < len(v), entry["file"]
    m = trimesh.Trimesh(v, f, process=False)
    m.merge_vertices(digits_vertex=3)
    return m


# [cheesecake] keep small parts intact, thin out the heavy ones
def reduce(m):
    keep = max(1500, int(len(m.faces) * target / total))
    if len(m.faces) <= keep:
        return m
    v, f = fast_simplification.simplify(
        m.vertices.astype("f4"), m.faces.astype("i4"), target_count=keep)
    return trimesh.Trimesh(v, f, process=False)


# [cheesecake] join pieces of a body that share a colour
groups, no_colour = {}, set()
for entry in index:
    top = entry["path"][0]
    rule = next((r for r in palette["rules"]
                 if any(fnmatchcase(top.lower(), p.lower()) for p in r["match"])), None)
    if not rule and not entry["rgb"]:
        no_colour.add(top)
    rgb = tuple(rule["rgb"] if rule else entry["rgb"] or (150, 150, 150))
    groups.setdefault((entry["body"], rgb), (entry, rule, []))[2].append(load(entry))

scene = trimesh.Scene()
materials = {}
lo, hi = np.full(3, np.inf), np.full(3, -np.inf)
for i, ((_, rgb), (entry, rule, parts)) in enumerate(groups.items()):
    top = entry["path"][0]
    label = rule["label"] if rule else top
    if rgb not in materials:
        materials[rgb] = trimesh.visual.material.PBRMaterial(
            name=label, baseColorFactor=[*srgb_to_linear(rgb), 1.0],
            metallicFactor=0.0, roughnessFactor=0.55, doubleSided=True)
    m = trimesh.util.concatenate(parts)
    m.merge_vertices(digits_vertex=3)
    lo, hi = np.minimum(lo, m.bounds[0]), np.maximum(hi, m.bounds[1])
    m = reduce(m)
    m.apply_scale(0.001)
    # [cheesecake] split hard edges so flat faces shade flat
    m = trimesh.graph.smooth_shade(m, angle=np.radians(30))
    m.visual = trimesh.visual.TextureVisuals(material=materials[rgb])
    name = f"{'/'.join(entry['path'])}#{i}"
    scene.add_geometry(m, node_name=name, geom_name=name)

OUT.write_bytes(scene.export(file_type="glb", include_normals=True))
print("size mm:", np.round(hi - lo, 1))
print("parts without a colour (grey):", sorted(no_colour) or "none")
print("meshes:", len(groups), "materials:", len(materials),
      "triangles:", total, "->", sum(len(g.faces) for g in scene.geometry.values()))
print(f"{OUT.name}: {OUT.stat().st_size / 1e6:.1f} MB")
