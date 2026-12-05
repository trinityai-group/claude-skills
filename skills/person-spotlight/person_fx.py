#!/usr/bin/env python3
"""Mac-friendly person effects on a real clip (free, local, Apple GPU).

Finds the people in every frame (torchvision DeepLabV3, BSD licence, weights from pytorch.org)
and applies one effect to everything that is NOT a person:
  spotlight  - background goes black & white and a little darker, people stay in colour
  blur       - background blurred (portrait look)
  mask       - writes the black/white mask video (for use in an editor)
Nothing in the picture is invented or replaced. Audio is copied from the original.

Run with the venv that already has torch:
  ~/projects/dalmeida-videos/.venv/bin/python person_fx.py in.mp4 out.mp4 --fx spotlight --start 0 --seconds 8
"""
import argparse, json, subprocess, sys
import numpy as np
import torch
import torch.nn.functional as F
from torchvision.models.segmentation import deeplabv3_resnet101, DeepLabV3_ResNet101_Weights

p = argparse.ArgumentParser()
p.add_argument("src"); p.add_argument("out")
p.add_argument("--fx", default="spotlight", choices=["spotlight", "blur", "mask"])
p.add_argument("--start", type=float, default=0); p.add_argument("--seconds", type=float, default=0)
p.add_argument("--work", type=int, default=640, help="long side used for finding people")
a = p.parse_args()

info = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
        "stream=width,height,r_frame_rate", "-of", "json", a.src]))["streams"][0]
W, H = info["width"], info["height"]; num, den = info["r_frame_rate"].split("/"); fps = float(num) / float(den)
dev = "mps" if torch.backends.mps.is_available() else "cpu"
weights = DeepLabV3_ResNet101_Weights.DEFAULT
model = deeplabv3_resnet101(weights=weights).eval().to(dev)
PERSON = weights.meta["categories"].index("person")
mean = torch.tensor([0.485, 0.456, 0.406], device=dev).view(1, 3, 1, 1)
std = torch.tensor([0.229, 0.224, 0.225], device=dev).view(1, 3, 1, 1)
s = a.work / max(W, H); w2, h2 = int(W * s) // 8 * 8, int(H * s) // 8 * 8

cut = ["-ss", str(a.start)] + (["-t", str(a.seconds)] if a.seconds else [])
rd = subprocess.Popen(["ffmpeg", "-v", "error", *cut, "-i", a.src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                      stdout=subprocess.PIPE)
wr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                       "-r", str(fps), "-i", "-", *cut, "-i", a.src, "-map", "0:v", "-map", "1:a?",
                       "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-movflags", "+faststart", "-shortest", a.out],
                      stdin=subprocess.PIPE)
prev, n = None, 0
with torch.no_grad():
    while True:
        buf = rd.stdout.read(W * H * 3)
        if len(buf) < W * H * 3: break
        fr = torch.frombuffer(bytearray(buf), dtype=torch.uint8).view(H, W, 3).to(dev).permute(2, 0, 1)[None].float() / 255
        small = F.interpolate(fr, size=(h2, w2), mode="bilinear", align_corners=False)
        prob = model((small - mean) / std)["out"].softmax(1)[:, PERSON:PERSON + 1]
        prev = prob if prev is None else 0.6 * prob + 0.4 * prev          # steadier edges between frames
        m = F.avg_pool2d(prev, 5, 1, 2)                                    # soften the edge
        m = F.interpolate(m, size=(H, W), mode="bilinear", align_corners=False).clamp(0, 1)
        m = ((m - 0.35) / 0.3).clamp(0, 1)
        if a.fx == "mask":
            out = m.expand(-1, 3, -1, -1)
        else:
            if a.fx == "spotlight":
                g = (fr * torch.tensor([0.299, 0.587, 0.114], device=dev).view(1, 3, 1, 1)).sum(1, keepdim=True)
                bg = (g * 0.8).expand(-1, 3, -1, -1)
            else:
                bg = F.interpolate(F.avg_pool2d(F.interpolate(fr, scale_factor=0.25, mode="bilinear"), 9, 1, 4),
                                   size=(H, W), mode="bilinear")
            out = fr * m + bg * (1 - m)
        wr.stdin.write((out[0].permute(1, 2, 0) * 255).clamp(0, 255).byte().cpu().numpy().tobytes())
        n += 1
        if n % 30 == 0: print(f"{n} frames", file=sys.stderr, flush=True)
wr.stdin.close(); wr.wait(); rd.wait()
print(json.dumps({"out": a.out, "frames": n, "fps": round(fps, 2), "device": dev, "fx": a.fx}))
