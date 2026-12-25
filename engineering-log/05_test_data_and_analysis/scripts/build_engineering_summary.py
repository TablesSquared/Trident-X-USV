"""Builds the 3-page engineering summary (Word) from figures and results already in the repository.

Output: 00_project_overview/engineering_summary_3_page.docx (convert to PDF with LibreOffice to check length).
Run from the repository root:  python 05_test_data_and_analysis/scripts/build_engineering_summary.py
Requires: python-docx.
"""
import os

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
FIG = os.path.join(ROOT, "07_figures_and_diagrams")
OUT = os.path.join(ROOT, "00_project_overview", "engineering_summary_3_page.docx")

NAVY = "16324F"
INK = RGBColor(0x22, 0x2B, 0x36)
MUTED = RGBColor(0x5B, 0x67, 0x75)
PILLARS = {  # pillar number -> (dark accent, light tint)
    1: ("1F5A8A", "E6EEF6"),
    2: ("0E7C7B", "E3F2F1"),
    3: ("B5651D", "F8EDE3"),
}
COLOUR_RENDER = os.path.join(FIG, "cad_renders", "full_boat_assembly_colour_coded_iso.png")
ASSEMBLY_IMG = COLOUR_RENDER if os.path.exists(COLOUR_RENDER) else os.path.join(FIG, "cad_renders", "full_boat_assembly_iso.png")
COLOUR_KEY = os.path.join(FIG, "cad_renders", "full_boat_assembly_colour_key.png")


def rgb(hex_):
    return RGBColor.from_string(hex_)


# --------------------------------------------------------------------------- low-level helpers
def shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    tcPr.append(shd)


def cell_margins(cell, top=60, bottom=60, left=110, right=110):
    tcPr = cell._tc.get_or_add_tcPr()
    mar = OxmlElement("w:tcMar")
    for side, v in (("top", top), ("bottom", bottom), ("start", left), ("end", right)):
        el = OxmlElement(f"w:{side}")
        el.set(qn("w:w"), str(v))
        el.set(qn("w:type"), "dxa")
        mar.append(el)
    tcPr.append(mar)


def borders(table, colour="FFFFFF", size=0, inside_h=None):
    """Sets all table borders; inside_h optionally gives a thin horizontal rule colour."""
    tblPr = table._tbl.tblPr
    b = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{edge}")
        if edge == "insideH" and inside_h:
            el.set(qn("w:val"), "single"); el.set(qn("w:sz"), "4"); el.set(qn("w:color"), inside_h)
        elif size:
            el.set(qn("w:val"), "single"); el.set(qn("w:sz"), str(size)); el.set(qn("w:color"), colour)
        else:
            el.set(qn("w:val"), "nil")
        b.append(el)
    tblPr.append(b)


def fixed_table(rows, cols, widths):
    t = doc.add_table(rows=rows, cols=cols)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    t._tbl.tblPr.append(layout)
    for j, w in enumerate(widths):
        t.columns[j].width = Cm(w)
        for r in t.rows:
            r.cells[j].width = Cm(w)
    return t


def run(p, text, size=None, bold=False, italic=False, colour=None):
    r = p.add_run(text.replace(" %", " %"))   # keep "75 %" on one line
    r.bold, r.italic = bold, italic
    if size:
        r.font.size = Pt(size)
    if colour is not None:
        r.font.color.rgb = colour
    return r


def spacer(pt=3):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = Pt(pt)


def add_field(paragraph, instr):
    r = paragraph.add_run()
    for tag, attr in (("w:fldChar", "begin"), ("w:instrText", None), ("w:fldChar", "end")):
        el = OxmlElement(tag)
        if attr:
            el.set(qn("w:fldCharType"), attr)
        else:
            el.set(qn("xml:space"), "preserve")
            el.text = instr
        r._r.append(el)
    return r


# --------------------------------------------------------------------------- document setup
doc = Document()
sec = doc.sections[0]
sec.page_height, sec.page_width = Cm(29.7), Cm(21.0)
sec.top_margin, sec.bottom_margin = Cm(1.5), Cm(1.4)
sec.left_margin = sec.right_margin = Cm(1.7)
sec.header_distance, sec.footer_distance = Cm(0.7), Cm(0.6)

st = doc.styles["Normal"]
st.font.name = "Calibri"
st._element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
st.font.size = Pt(9.3)
st.font.color.rgb = INK
st.paragraph_format.space_after = Pt(3)
st.paragraph_format.line_spacing = 1.06

# Header (pages 2-3) and footer (all pages)
sec.different_first_page_header_footer = True
hp = sec.header.paragraphs[0]
run(hp, "Link Lockdown Surface Robot  ·  Engineering Summary", 8, colour=MUTED)
hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
for footer in (sec.footer, sec.first_page_footer):
    fp = footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run(fp, "Trident-X 2026  ·  Evidence-traced; full record in the repository  ·  Page ", 7.5, colour=MUTED)
    r = add_field(fp, "PAGE")
    r.font.size, r.font.color.rgb = Pt(7.5), MUTED
    run(fp, " of 3", 7.5, colour=MUTED)


# --------------------------------------------------------------------------- building blocks
def title_banner():
    t = fixed_table(1, 1, [17.6])
    borders(t)
    c = t.cell(0, 0)
    shade(c, NAVY)
    cell_margins(c, 160, 160, 260, 260)
    p = c.paragraphs[0]
    p.paragraph_format.space_after = Pt(1)
    run(p, "LINK LOCKDOWN SURFACE ROBOT", 18, bold=True, colour=RGBColor(0xFF, 0xFF, 0xFF))
    p2 = c.add_paragraph()
    p2.paragraph_format.space_after = Pt(0)
    run(p2, "Engineering Summary  ·  Trident-X 2026  ·  MARLIN Robotics 2026: Link Lockdown", 9.5,
        colour=RGBColor(0xC9, 0xD6, 0xE3))
    p3 = c.add_paragraph()
    p3.paragraph_format.space_after = Pt(0)
    run(p3, "31 October 2026", 8.5, italic=True, colour=RGBColor(0xC9, 0xD6, 0xE3))


def kpi_strip(items):
    t = fixed_table(1, len(items), [17.6 / len(items)] * len(items))
    borders(t)
    for cell, (value, label, accent) in zip(t.rows[0].cells, items):
        shade(cell, PILLARS[accent][1])
        cell_margins(cell, 70, 70, 80, 80)
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(0)
        run(p, value, 14, bold=True, colour=rgb(PILLARS[accent][0]))
        q = cell.add_paragraph()
        q.alignment = WD_ALIGN_PARAGRAPH.CENTER
        q.paragraph_format.space_after = Pt(0)
        q.paragraph_format.line_spacing = 1.0
        run(q, label, 7.5, colour=MUTED)


def section_band(number, text):
    dark, _ = PILLARS[number]
    t = fixed_table(1, 2, [1.1, 16.5])
    borders(t)
    a, b = t.rows[0].cells
    shade(a, dark)
    shade(b, dark)
    for c in (a, b):
        cell_margins(c, 70, 70, 120, 120)
        c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    pa = a.paragraphs[0]
    pa.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pa.paragraph_format.space_after = Pt(0)
    run(pa, str(number), 15, bold=True, colour=RGBColor(0xFF, 0xFF, 0xFF))
    pb = b.paragraphs[0]
    pb.paragraph_format.space_after = Pt(0)
    run(pb, text.upper(), 11.5, bold=True, colour=RGBColor(0xFF, 0xFF, 0xFF))
    spacer(4)


def subhead(text, pillar):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(1)
    run(p, text, 10, bold=True, colour=rgb(PILLARS[pillar][0]))


def para(text, lead=None, pillar=None):
    p = doc.add_paragraph()
    if lead:
        run(p, lead, bold=True, colour=rgb(PILLARS[pillar][0]) if pillar else None)
    run(p, text)
    return p


def bullet(text, lead, pillar):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(1.5)
    run(p, lead + " ", bold=True, colour=rgb(PILLARS[pillar][0]))
    run(p, text)


def callout(text, lead, pillar):
    dark, light = PILLARS[pillar]
    t = fixed_table(1, 2, [0.18, 17.42])
    borders(t)
    bar, body = t.rows[0].cells
    shade(bar, dark)
    shade(body, light)
    cell_margins(bar, 0, 0, 0, 0)
    cell_margins(body, 70, 70, 140, 120)
    p = body.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    run(p, lead + " ", bold=True, colour=rgb(dark))
    run(p, text, 8.8)
    spacer(4)


def data_table(rows, widths, caption, pillar):
    dark, light = PILLARS[pillar]
    t = fixed_table(len(rows), len(rows[0]), widths)
    borders(t, inside_h="D5DBE1")
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            c = t.cell(i, j)
            cell_margins(c, 40, 40, 90, 90)
            c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            p = c.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.0
            if i == 0:
                shade(c, dark)
                run(p, str(val), 8.3, bold=True, colour=RGBColor(0xFF, 0xFF, 0xFF))
            else:
                if i % 2 == 0:
                    shade(c, light)
                run(p, str(val), 8.3, bold=(j == 0))
    caption_line(caption)


def caption_line(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(5)
    run(p, text, 7.6, italic=True, colour=MUTED)


def image(path, width_cm, caption):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(0)
    p.add_run().add_picture(path, width=Cm(width_cm))
    caption_line(caption)


def images_row(items, caption):
    widths = [w + 0.3 for _, w in items]
    t = fixed_table(1, len(items), widths)
    borders(t)
    for cell, (path, w) in zip(t.rows[0].cells, items):
        cell_margins(cell, 0, 0, 40, 40)
        cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        cell.paragraphs[0].paragraph_format.space_after = Pt(0)
        cell.paragraphs[0].add_run().add_picture(path, width=Cm(w))
    caption_line(caption)


MEDIA = os.path.join(FIG, "media")


def media_exists(filename):
    return os.path.exists(os.path.join(MEDIA, filename))


def fill_slot(cell, kind, title, filename, pillar, max_w_cm=4.1, max_h_cm=2.5):
    """Places an image from 07_figures_and_diagrams/media/ with its title. Missing media leaves the cell empty
    (callers filter with media_exists, so no placeholder boxes end up in the document)."""
    dark, light = PILLARS[pillar]
    path = os.path.join(MEDIA, filename)
    if kind != "image" or not os.path.exists(path):
        return
    from PIL import Image as _Img
    w_px, h_px = _Img.open(path).size
    w_cm = min(max_w_cm, max_h_cm * w_px / h_px)
    cell_margins(cell, 20, 20, 20, 20)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(0)
    p.add_run().add_picture(path, width=Cm(w_cm))
    q = cell.add_paragraph()
    q.alignment = WD_ALIGN_PARAGRAPH.CENTER
    q.paragraph_format.space_after = Pt(0)
    run(q, title, 7, bold=True, colour=rgb(dark))


def row_height(row, cm):
    trPr = row._tr.get_or_add_trPr()
    h = OxmlElement("w:trHeight")
    h.set(qn("w:val"), str(int(cm * 567)))
    h.set(qn("w:hRule"), "exact")
    trPr.append(h)


def media_row(slots, caption, pillar, height_cm=2.9, gap=0.25):
    """slots: list of (kind, title, filename); slots without a media file are dropped. Gap columns separate the boxes."""
    slots = [s for s in slots if s[0] == "image" and media_exists(s[2])]
    n = len(slots)
    w = (17.6 - gap * (n - 1)) / n
    widths = []
    for i in range(n):
        widths.append(w)
        if i < n - 1:
            widths.append(gap)
    t = fixed_table(1, len(widths), widths)
    borders(t)
    row_height(t.rows[0], height_cm)
    for i, s in enumerate(slots):
        fill_slot(t.rows[0].cells[i * 2], *s, pillar)
    caption_line(caption)


# =========================================================================== PAGE 1
title_banner()
spacer(5)
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(4)
run(p, "Mission. ", bold=True, colour=rgb(NAVY))
run(p, "An unmanned surface vehicle on the MARLIN kit for a 2.9 × 1.9 m, 500 mm-deep pool. It must find a radio "
       "Beacon in the 20 s Autonomous Period, then carry the three submerged Moorings (≈ 0.4 kg each) to its Starting "
       "Area (10 pts each), chain Hex Links to its Alliance Bollards (1 pt each; flipping changes colour) and Berth in "
       "the Anchorage (5 pts per robot). Rules come from the Game "
       "Manual v1.0, and every figure is traced to a team file. Estimates and simulations are labelled.")

# Overall dimensions: CAD envelope incl. turbine pods, excl. Beacon models (cad_dimensional_review.md, Table 4.2-2).
# Net weight: WeightsData budget, hull V1.1.3 1.420 kg + equipment 2.729 kg, no payload (buoyancy doc, Table 1.6-1).
kpi_strip([
    ("415 mm", "length, bow to stern\n(incl. turbine pods)", 1),
    ("323 mm", "width across the\nturbine pods", 1),
    ("440 mm", "height, pod bottom\nto top of the rack", 1),
    ("≈ 4.15 kg", "net weight, no payload\n(estimated from part masses)", 3),
])
spacer(6)

if ASSEMBLY_IMG == COLOUR_RENDER and os.path.exists(COLOUR_KEY):
    images_row([(ASSEMBLY_IMG, 5.9), (os.path.join(FIG, "cad_renders", "full_boat_assembly_colour_coded_front.png"), 4.3),
                (COLOUR_KEY, 5.6)],
               "Figure 1 — Full assembly, colour-coded by subsystem (isometric and front views), with the Beacon "
               "carried on the net fork. Read-only export from Inventor 2027.")
else:
    images_row([(ASSEMBLY_IMG, 8.4), (os.path.join(FIG, "cad_renders", "hull_v1_1_3_iso.png"), 8.4)],
               "Figure 1 — Full assembly (left) and demihull V1.1.3 (right). Read-only export from Inventor 2027.")

section_band(1, "Mechanical Engineering & Design")
bullet("Twin demihulls, each 400 × 80 × 124 mm, at 227 mm spacing (S/L 0.57, inside the 0.2–0.6 catamaran "
       "literature range). Each hull is printed as two hollow halves.", "Hull.", 1)
bullet("Seven nose profiles were tested in Autodesk CFD (1 m/s, 3 batches). The Haack family beat the parabolic, cone, "
       "elliptical and ogive noses by 17–53 %. The three Haack variants were tied within 0.9 %, inside the 1–3 % "
       "run-to-run noise; LD-Haack, the lowest in both batches, was chosen.", "CFD-led bow.", 1)
bullet("Mass, not volume, was the limit. v1.1.1.x sat below the design waterline with 2 Moorings aboard. V1.1.3 cut 0.62 kg "
       "of hull mass while keeping 5.38 L of displacement, leaving a +0.43 kg reserve (+1.45 kg before submersion).",
       "Buoyancy.", 1)
bullet("Two spool units, inspired by the Bambu Lab AMS feeder: servo → Ø70 mm, 48-tooth gear → Ø24.6 mm, "
       "16-tooth pinion (helical, 3:1 speed-up) → Ø60 mm drum with Ø90 mm flanges, cord and hook.", "Mooring retrieval.", 1)
bullet("Forklift-inspired: two servo-driven vertical racks lift a two-tine fork that scoops Hex Links so they "
       "can be flipped to our colour.", "Hex Link collection.", 1)

images_row([(os.path.join(FIG, "plots", "cfd_nose_tip_drag_comparison.png"), 12.5)],
           "Figure 2 — Nose-tip pressure drag by profile (water, 1 m/s); the batches used different meshes and "
           "are not compared with each other (repository Figure 1.2-1).")

# =========================================================================== PAGE 2
doc.add_page_break()
subhead("Mechanisms in motion and turbine development", 1)
media_row([
    ("image", "Net / gate mechanism moving", "net_gate_motion.png"),
    ("image", "Spool (fishing) mechanism moving", "spool_motion.png"),
    ("image", "Turbine CFD: before (original Ø)", "turbine_cfd_before.png"),
    ("image", "Turbine CFD: after (increased Ø)", "turbine_cfd_after.png"),
], "Figure 3 — Net fork raised by the racks (team Inventor recording) and the spool paying out cord (representative "
   "animation; clips in 07_figures_and_diagrams/media/clips/), then the turbine-diameter CFD comparison (team "
   "screenshots, 31 Oct 2026).", 1)

slicer = [(title, fname) for title, fname in [("1. Normal slicer, normal supports", "slicer_normal_supports.png"),
                                              ("2. Unlayered, no supports (unreliable)", "slicer_nonlinear.png"),
                                              ("3. Normal slicer, custom support (adopted)", "slicer_custom_support.png")]
          if media_exists(fname)]
img_w = (17.6 - 5.3 - 0.2 * len(slicer)) / len(slicer)
widths = [5.3]
for _ in slicer:
    widths += [0.2, img_w]
t = fixed_table(1, len(widths), widths)
borders(t)
row_height(t.rows[0], 3.5)
body = t.rows[0].cells[0]
shade(body, PILLARS[1][1])
cell_margins(body, 70, 70, 110, 90)
body.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
p = body.paragraphs[0]
p.paragraph_format.space_after = Pt(0)
p.paragraph_format.line_spacing = 1.0
run(p, "Printing: three approaches. ", bold=True, colour=rgb(PILLARS[1][0]))
run(p, "Unlayered (no supports) saved 15 % filament on paper but proved unreliable, so it was not adopted. "
       "Chosen: a custom premade support designed into the turbine, cutting slicer support by 75 % "
       "(1.0 vs 4.0 g per half) and time by 6 %.", 7.8)
for k, (title, fname) in enumerate(slicer):
    fill_slot(t.rows[0].cells[2 + 2 * k], "image", title, fname, 1, max_w_cm=img_w - 0.3, max_h_cm=2.3)
caption_line("Figure 4 — The turbine in the normal and Unlayered slicers (slicer previews).")

section_band(2, "Programming, Electronics & Sensor Integration")
para("MARLIN is a thin-client system. Our Python runs on the Team Laptop (MARLIN VSCode Extension), and the "
     "Robot Controller relays commands to the Robot Brain over Bluetooth. All electronics are official and "
     "unmodified (<R6>): one Brain, one 7.4 V 2S battery, an IMU on S6, a Radio Receiver on S4 and thrusters on M1/M8.",
     "Architecture. ", 2)

data_table([
    ["Function", "What it does", "Status"],
    ["auto_calibrate_compass", "Spins the robot; hard-iron offsets and soft-iron scale from magnetometer extremes", "Implemented"],
    ["get_heading", "Calibrated heading = atan2(y, x), 0–359°", "Implemented"],
    ["scan", "Rotates 360° (gyro-integrated) and keeps the heading with the strongest Beacon RSSI", "Implemented"],
    ["turn_to_direction", "Closed-loop heading control with ramp-down and counter-thrust braking", "Implemented"],
    ["move", "Drives forward while the Beacon RSSI is above a threshold (return to the Starting Area not yet written)", "Written, not called"],
    ["driver", "Arcade thruster mixing from the left stick; button X runs compass calibration", "Implemented"],
    ["Mechanism control", "Servo commands for the fishing and net mechanisms", "To do"],
], [3.9, 11.1, 2.6], "Table 1 — Software modules in main.py (proof of concept).", 2)

subhead("Beacon connectivity experiment", 2)
para("A teammate noticed that bending or raising the receiver lead improved the connection to the Beacon. "
     "Coiling it to imitate an antenna then improved the observed results greatly. The likely factors are lead height "
     "above the water, orientation and effective electrical length. This is an observation, not a tuned antenna: the "
     "Beacon frequency and the coil's properties were not measured. Whether coiling counts as altering electrical "
     "function (<R6 d>) will be confirmed with the Head Referee.")

subhead("Validation in simulation", 2)
para("No pool logs exist yet, so the unchanged main.py was run against a simulated MARLIN SDK: yaw dynamics, a "
     "distorted magnetometer, the gyro, and noisy directional RSSI. These tests check the logic; the physical "
     "constants are assumptions.")

data_table([
    ["Test", "Result"],
    ["Compass calibration", "Recovers the simulated distortion; max heading error 2°, mean 0.43°; the spin takes 15 s"],
    ["Beacon scan (20 runs per level)", "Within ±20° of the Beacon: 17/20 at 1 dB, 13/20 at 3 dB, 10/20 at 6 dB RSSI noise"],
    ["Heading controller", "10/10 turns settle (mean 7.2 s) only if the gyro sign is opposite to the heading change; "
                           "otherwise the brake reinforces the spin (0/10). To be checked on the robot"],
    ["Autonomous time budget", "Scan 7.3 s + turn 7.2 s = 14.5 s of 20 s, so calibration must happen before the match"],
], [4.6, 13.0], "Table 2 — Simulation test results (05_test_data_and_analysis/software_simulation).", 2)

callout("Signal quality limits the scan, which ties the wire experiment directly to autonomous reliability. "
        "Next: pre-match calibration, a joystick dead-zone, verifying the gyro sign, then approach-and-return and "
        "servo control for both mechanisms.", "What we learned.", 2)

# =========================================================================== PAGE 3
doc.add_page_break()
section_band(3, "Competition Strategy & Project Management")
para("Our spreadsheet enumerates every Driver-period outcome for an alliance: 0–3 Moorings × 0–56 Hex Links × "
     "0–2 Berthed robots, 684 combinations. A Monte-Carlo sheet simulates matches. After correction against the manual "
     "(shared Moorings and Hex Links; in Qualifications no robot scores Berthing if more than 3 robots Berth, <SG5>), 372 of the 684 "
     "combinations reach 46 points.", "Scoring analysis. ", 3)

image(os.path.join(FIG, "plots", "scoring_hex_links_needed_for_46_points.png"), 12.6,
      "Figure 5 — Hex Links needed to reach 46 points. Without Moorings the target exceeds the 28 Hex Links of our "
      "colour; with 2 Moorings and 2 Berthed robots only 16 are needed. (Repository Figure 3.3-1.)")

data_table([
    ["#", "Objective", "Reasoning (manual reference)"],
    ["1", "Moorings (10 pts)", "One Mooring = 10 Hex Links, and only 3 exist, so each one scored is also denied to the opponent (p. 9, 24)"],
    ["2", "Berth at the end (5 pts each)", "Cheap points, but nobody scores if over capacity, so coordinate with the partner (<SG5>)"],
    ["3", "Hex Links, flipping opponent colour", "Flipping lifts our ceiling above 28 and lowers theirs (<SC3>)"],
    ["4", "Autonomous Beacon (10 pts)", "Decides the Autonomous Bonus and two tiebreakers (<SC2>, <C8>)"],
], [1.0, 5.2, 11.4], "Table 3 — Strategy priorities (proposed; to be refined after practice matches).", 3)

callout("Defence stays within the rules: de-scoring (<SG4>), contesting the Anchorage, and trapping or pinning "
        "an opponent for no more than a 5-second count (<G15>). Strategies aimed at capsizing or damaging opponents are excluded "
        "(<G12>, <G17>).", "Permitted disruption.", 3)

subhead("R&D process", 3)
data_table([
    ["When", "Milestone"],
    ["from 11 Aug", "Game Manual v1.0 released; rules analysis and scoring model"],
    ["27 Sep", "MARLIN starter-kit CAD baseline"],
    ["by 14 Oct", "Three CFD batches; hull-form research"],
    ["21 Oct", "Electronics integrated into the CAD assembly"],
    ["29 Oct", "Fishing spool and gears V2.1"],
    ["30 Oct", "Full assembly V5: hull V1.1.3, net mechanism, non-planar print trial"],
], [2.4, 15.2], "Table 4 — Development milestones. Each cycle recorded objective → experiment → finding → decision.", 3)

para("Pool validation of the mechanisms, measured flotation, an RSSI-versus-distance log and the team role "
     "breakdown. All are tracked in the repository's Missing Information Register.", "Open items. ", 3)

doc.save(OUT)
print("saved", OUT, "| assembly image:", os.path.basename(ASSEMBLY_IMG))
