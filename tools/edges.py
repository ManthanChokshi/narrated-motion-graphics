#!/usr/bin/env python3
"""Finds thin strips along the edge of the frame that do not belong to the picture: a card or a sheet that stops short, or
one that shakes off the edge.

    edges.py <video>

Reads every frame and prints the times where a strip up to 24 px wide runs along most of an edge and differs strongly from
the picture just inside it. A planned move, such as a sheet sliding in, shows up too: look at each one before changing it.
"""
import subprocess
import sys

import numpy as np


def probe(video):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate",
                          "-of", "csv=p=0", video], capture_output=True, text=True, check=True).stdout.strip().split(",")
    a, b = out[2].split("/")
    return int(out[0]), int(out[1]), int(a) / int(b)


if len(sys.argv) != 2:
    sys.exit(__doc__)
video = sys.argv[1]
W, H, fps = probe(video)
pipe = subprocess.Popen(["ffmpeg", "-v", "error", "-i", video, "-f", "rawvideo", "-pix_fmt", "gray", "-"], stdout=subprocess.PIPE)
found, n = [], 0
while True:
    raw = pipe.stdout.read(W * H)
    if len(raw) < W * H:
        break
    f = np.frombuffer(raw, "u1").reshape(H, W)
    for name, edge in (("top", f[:40]), ("bottom", f[::-1][:40]), ("left", f[:, :40].T), ("right", f[:, ::-1][:, :40].T)):
        inside = np.median(edge[30:40], axis=0)[None, :]
        share = (np.abs(edge[:26:2].astype("i2") - inside) > 45).mean(1)      # per line: how much of it differs from the inside
        lines = int((share > .7).sum())
        if lines and share[-1] < .3:
            found.append((n, name, lines * 2))
    n += 1
print(f"{n} frames read, {len({x[0] for x in found})} with a strip along an edge")
for frame, name, px in found:
    print(f"  {frame / fps:6.2f} s  {name:6s} about {px} px")
