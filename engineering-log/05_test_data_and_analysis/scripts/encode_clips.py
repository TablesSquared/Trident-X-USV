"""Turns the frame sequences from render_animation_frames.ps1 into MP4 clips, GIF previews and still strips.

Run from the repository root:
    python 05_test_data_and_analysis/scripts/encode_clips.py <frames_dir>
Outputs go to 07_figures_and_diagrams/media/clips/ (MP4 + GIF) and 07_figures_and_diagrams/media/ (still strips).
Requires: Pillow, ffmpeg on PATH.
"""
import os
import shutil
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
MEDIA = os.path.join(ROOT, "07_figures_and_diagrams", "media")
CLIPS = os.path.join(MEDIA, "clips")
FPS = 24

# clip folder -> (output name, title, subtitle, representative?)
CLIP_INFO = {
    "spin_full_design": ("01_full_design_360_spin", "Full design: 360° view",
                         "Colour key: hull blue · propulsion orange · electronics green · structure grey · "
                         "fishing purple · net red · Beacon yellow", False),
    "closeup_spatula": ("02_closeup_spatula", "Close-up: net spatula (fork)", "Spatula.ipt", False),
    "closeup_hook": ("03_closeup_hook", "Close-up: three-prong hook",
                     "Generic 70 mm hook: representation only, not a team CAD part", True),
    "closeup_floatie": ("04_closeup_floatie", "Close-up: floatie (demihull V1.1.3)",
                        "CompleteHullV1.1.3.ipt · 400 × 80 × 124 mm", False),
    "mechanism_net_gate": ("05_mechanism_net_gate", "Net / gate mechanism",
                           "Servo gears drive the vertical racks, lifting the fork and the carried Beacon", True),
    "mechanism_spool": ("06_mechanism_spool", "Fishing (spool) mechanism",
                        "Servo gear turns the spool; cord pays out and the hook drops below the hull, then winds in", True),
    "closeup_mech_net_fork": ("10_closeup_mech_net_fork", "Close-up: net fork lifting the Beacon",
                              "Racks raise the two-tine fork; servo gears turn on each side", True),
    "closeup_mech_net_gear_rack": ("11_closeup_mech_net_gear_rack", "Close-up: servo gear driving the rack",
                                   "Beacon hidden in this shot so the gear-to-rack mesh is visible", True),
    "closeup_mech_spool": ("12_closeup_mech_spool", "Close-up: spool and gear train",
                           "Servo gear drives the pinion; the spools turn and pay out cord", True),
}


def font(size, bold=False):
    for name in (("segoeuib.ttf" if bold else "segoeui.ttf"), ("arialbd.ttf" if bold else "arial.ttf")):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def background(size):
    w, h = size
    bg = Image.new("RGB", size)
    top, bottom = (246, 248, 250), (214, 222, 230)
    px = bg.load()
    for y in range(h):
        t = y / (h - 1)
        c = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        for x in range(w):
            px[x, y] = c
    return bg


def compose(frame_path, bg, title, subtitle, representative):
    im = Image.open(frame_path).convert("RGBA")
    canvas = bg.copy().convert("RGBA")
    canvas.alpha_composite(im)
    d = ImageDraw.Draw(canvas)
    w, h = canvas.size
    d.rectangle([0, 0, w, 58], fill=(22, 50, 79, 235))
    d.text((24, 9), title, font=font(26, True), fill=(255, 255, 255))
    d.text((24, 40) if False else (w - 24, 18), "Trident-X 2026 · Link Lockdown", font=font(15), fill=(201, 214, 227),
           anchor="ra")
    d.text((24, h - 34), subtitle, font=font(16), fill=(60, 72, 86))
    if representative:
        tag = "REPRESENTATIVE ANIMATION: motion and stroke are illustrative, not measured"
        tw = d.textlength(tag, font=font(14, True))
        d.rounded_rectangle([w - tw - 44, 72, w - 20, 102], radius=6, fill=(181, 101, 29))
        d.text((w - tw - 32, 78), tag, font=font(14, True), fill=(255, 255, 255))
    return canvas.convert("RGB")


def encode(frames_dir):
    os.makedirs(CLIPS, exist_ok=True)
    made = []
    for folder, (name, title, subtitle, rep) in CLIP_INFO.items():
        src = os.path.join(frames_dir, folder)
        if not os.path.isdir(src):
            print("missing frames:", folder)
            continue
        files = sorted(f for f in os.listdir(src) if f.endswith(".png"))
        tmp = tempfile.mkdtemp(prefix=f"{folder}_")
        bg = background(Image.open(os.path.join(src, files[0])).size)
        for i, f in enumerate(files):
            compose(os.path.join(src, f), bg, title, subtitle, rep).save(os.path.join(tmp, f"c{i:04d}.png"))
        mp4 = os.path.join(CLIPS, name + ".mp4")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(tmp, "c%04d.png"),
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-movflags", "+faststart", mp4], check=True)
        gif = os.path.join(CLIPS, name + ".gif")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mp4, "-vf",
                        "fps=12,scale=560:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse",
                        gif], check=True)
        if folder in ("mechanism_net_gate", "mechanism_spool"):
            base = "net_gate_motion" if folder == "mechanism_net_gate" else "spool_motion"
            # Single end-of-stroke frame for the report slot, plus a 3-step sequence strip for the documents.
            shutil.copy(os.path.join(tmp, f"c{len(files) // 2:04d}.png"), os.path.join(MEDIA, base + ".png"))
            make_strip([os.path.join(tmp, f"c{i:04d}.png") for i in (0, len(files) // 4, len(files) // 2)],
                       os.path.join(MEDIA, base + "_sequence.png"), ["start", "moving", "end of stroke"])
        made.append((mp4, len(files) / FPS))
        shutil.rmtree(tmp)
    # Showreel: all clips back to back
    listing = os.path.join(CLIPS, "_concat.txt")
    with open(listing, "w") as f:
        for mp4, _ in made:
            f.write(f"file '{mp4.replace(os.sep, '/')}'\n")
    reel = os.path.join(CLIPS, "00_showreel_all_clips.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", listing, "-c", "copy", reel],
                   check=True)
    os.remove(listing)
    for mp4, secs in made:
        print(f"{os.path.basename(mp4)}  {secs:.1f} s")
    print("showreel:", reel)


def make_strip(paths, out, labels):
    ims = [Image.open(p) for p in paths]
    w, h = ims[0].size
    scale = 640 / w
    tw, th = int(w * scale), int(h * scale)
    strip = Image.new("RGB", (tw * len(ims) + 12 * (len(ims) - 1), th + 30), "white")
    d = ImageDraw.Draw(strip)
    for i, (im, lab) in enumerate(zip(ims, labels)):
        x = i * (tw + 12)
        strip.paste(im.resize((tw, th), Image.LANCZOS), (x, 30))
        d.text((x + 4, 4), f"{i + 1}. {lab}", font=font(18, True), fill=(22, 50, 79))
    strip.save(out)


if __name__ == "__main__":
    encode(sys.argv[1])
