#!/usr/bin/env python3
"""Visual Style Builder: measure a reference reel so its style can be written down.

Our own code ($0, local, no network). Measures what can be measured: pace (cuts),
frame size, light, colour/grade and the main colours. Saves one frame per shot and a
contact sheet so Claude can read layout, captions, B-roll, transitions and framing.

Usage: python3 -I style_scan.py <video> <out_dir> [--scene 0.30]
Out:   <out_dir>/scan.json, sheet.jpg, shots/shot_NN.jpg, STYLE-CARD.md (draft)
"""
import json, os, re, subprocess, sys
import numpy as np
from PIL import Image

def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)

def probe(path):
    r = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
             "stream=width,height,r_frame_rate:format=duration", "-of", "json", path])
    d = json.loads(r.stdout)
    s = d["streams"][0]
    num, den = s["r_frame_rate"].split("/")
    return float(d["format"]["duration"]), int(s["width"]), int(s["height"]), float(num) / float(den)

def cuts(path, thr):
    r = run(["ffmpeg", "-hide_banner", "-i", path, "-vf", f"select='gt(scene,{thr})',showinfo",
             "-an", "-f", "null", "-"])
    return [float(m) for m in re.findall(r"pts_time:([0-9.]+)", r.stderr)]

def grab(path, t, out):
    run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.2f}", "-i", path, "-frames:v", "1",
         "-vf", "scale=360:-2", out])
    return os.path.exists(out)

def colour_stats(imgs):
    px = np.concatenate([np.asarray(i.convert("RGB").resize((64, 114))).reshape(-1, 3) for i in imgs]).astype(float)
    hsv = np.concatenate([np.asarray(i.convert("HSV").resize((64, 114))).reshape(-1, 3) for i in imgs]).astype(float)
    luma = 0.299 * px[:, 0] + 0.587 * px[:, 1] + 0.114 * px[:, 2]
    warm = float((px[:, 0] - px[:, 2]).mean())
    # simple k-means for the 5 main colours
    rng = np.random.default_rng(0)
    c = px[rng.choice(len(px), 5, replace=False)]
    for _ in range(12):
        lab = ((px[:, None, :] - c[None]) ** 2).sum(-1).argmin(1)
        c = np.array([px[lab == k].mean(0) if (lab == k).any() else c[k] for k in range(5)])
    share = np.bincount(lab, minlength=5) / len(lab)
    order = share.argsort()[::-1]
    pal = [{"hex": "#%02X%02X%02X" % tuple(int(v) for v in c[k]), "share": round(float(share[k]), 3)} for k in order]
    return {
        "brightness_0_255": round(float(luma.mean()), 1),
        "contrast_std": round(float(luma.std()), 1),
        "saturation_0_255": round(float(hsv[:, 1].mean()), 1),
        "warm_minus_cool": round(warm, 1),
        "crushed_blacks_pct": round(float((luma < 16).mean() * 100), 1),
        "clipped_whites_pct": round(float((luma > 240).mean() * 100), 1),
        "palette": pal,
    }

def words(st):
    b, c, s, w = st["brightness_0_255"], st["contrast_std"], st["saturation_0_255"], st["warm_minus_cool"]
    return ", ".join([
        "dark/moody" if b < 85 else "bright/airy" if b > 150 else "mid exposure",
        "high contrast" if c > 70 else "soft/flat contrast" if c < 45 else "normal contrast",
        "muted colour" if s < 70 else "punchy colour" if s > 130 else "natural colour",
        "warm grade" if w > 12 else "cool/teal grade" if w < -8 else "neutral white balance",
    ])

def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    src, out = sys.argv[1], sys.argv[2]
    thr = float(sys.argv[sys.argv.index("--scene") + 1]) if "--scene" in sys.argv else 0.30
    os.makedirs(os.path.join(out, "shots"), exist_ok=True)
    dur, w, h, fps = probe(src)
    cs = [t for t in cuts(src, thr) if 0.15 < t < dur - 0.15]
    bounds = [0.0] + cs + [dur]
    shots = [(a, b) for a, b in zip(bounds, bounds[1:]) if b - a > 0.05]
    lens = [b - a for a, b in shots]
    imgs, files = [], []
    for i, (a, b) in enumerate(shots[:40]):
        f = os.path.join(out, "shots", f"shot_{i + 1:02d}.jpg")
        if grab(src, a + min(0.4, (b - a) / 2), f):
            imgs.append(Image.open(f)); files.append(f)
    first3 = len([t for t in cs if t < 3])
    scan = {
        "source": os.path.basename(src), "duration_s": round(dur, 2), "size": f"{w}x{h}",
        "aspect": "9:16" if abs(w / h - 9 / 16) < 0.02 else "16:9" if abs(w / h - 16 / 9) < 0.02 else f"{w}:{h}",
        "fps": round(fps, 2), "scene_threshold": thr,
        "cuts": len(cs), "cuts_per_min": round(len(cs) / dur * 60, 1),
        "avg_shot_s": round(float(np.mean(lens)), 2), "shortest_shot_s": round(min(lens), 2),
        "longest_shot_s": round(max(lens), 2), "cuts_in_first_3s": first3,
        "cut_times_s": [round(t, 2) for t in cs],
        "grade": colour_stats(imgs) if imgs else {},
        "note": "Cuts = hard changes only. Zooms, punch-ins and graphics on one take are not counted; read the sheet.",
    }
    if imgs:
        scan["grade_words"] = words(scan["grade"])
        cols = 6; tw, th = imgs[0].size
        sheet = Image.new("RGB", (cols * tw, -(-len(imgs) // cols) * th), "black")
        for k, im in enumerate(imgs):
            sheet.paste(im.resize((tw, th)), ((k % cols) * tw, (k // cols) * th))
        sheet.save(os.path.join(out, "sheet.jpg"), quality=85)
    json.dump(scan, open(os.path.join(out, "scan.json"), "w"), indent=2)
    tpl = os.path.join(os.path.dirname(__file__), "..", "templates", "STYLE-CARD.md")
    card = open(tpl).read()
    g = scan.get("grade", {})
    fill = {
        "{{SOURCE}}": scan["source"], "{{DURATION}}": str(scan["duration_s"]), "{{ASPECT}}": scan["aspect"],
        "{{CUTS_MIN}}": str(scan["cuts_per_min"]), "{{AVG_SHOT}}": str(scan["avg_shot_s"]),
        "{{FIRST3}}": str(first3), "{{GRADE_WORDS}}": scan.get("grade_words", "n/a"),
        "{{PALETTE}}": " · ".join(f'{p["hex"]} ({int(p["share"] * 100)}%)' for p in g.get("palette", [])),
    }
    for k, v in fill.items():
        card = card.replace(k, v)
    open(os.path.join(out, "STYLE-CARD.md"), "w").write(card)
    print(json.dumps({k: scan[k] for k in ("duration_s", "aspect", "cuts", "cuts_per_min", "avg_shot_s", "cuts_in_first_3s")}))
    print("grade:", scan.get("grade_words"))
    print("look at:", os.path.join(out, "sheet.jpg"), "| fill:", os.path.join(out, "STYLE-CARD.md"))

if __name__ == "__main__":
    main()
