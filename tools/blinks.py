#!/usr/bin/env python3
"""Finds one-frame flashes: something that is on screen for a single frame, or missing for one.

    blinks.py <video> [limit]        limit: how strong a change has to be, 0 to 255 (default 9)

The frame is cut into tiles. A tile blinks when it differs from the frame before and the frame after, those two agree with
each other, and nothing near it is moving. Hits that are meant to last one frame show up too: look at each one.
"""
import subprocess
import sys

import numpy as np

if len(sys.argv) < 2:
    sys.exit(__doc__)
video, limit = sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 9.0
out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate",
                      "-of", "csv=p=0", video], capture_output=True, text=True, check=True).stdout.strip().split(",")
w0, h0 = int(out[0]), int(out[1])
a, b = out[2].split("/")
fps = int(a) / int(b)
W, H, TW, TH = (216, 384, 18, 24) if h0 > w0 else (384, 216, 24, 18)
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-vf", f"scale={W}:{H}:flags=area", "-f", "rawvideo", "-pix_fmt", "gray", "-"],
                     capture_output=True, check=True).stdout
f = np.frombuffer(raw, "u1").reshape(-1, H, W).astype("i2")


def tiles(diff):
    return np.abs(diff).reshape(H // TH, TH, W // TW, TW).mean((1, 3))


def around(m):
    """The largest change within two tiles: something moving through shows up here a frame earlier or later."""
    q = np.pad(m, 2)
    return np.max([q[2 + dy:2 + dy + m.shape[0], 2 + dx:2 + dx + m.shape[1]] for dy in range(-2, 3) for dx in range(-2, 3)], axis=0)


change = [np.zeros((H // TH, W // TW))] + [tiles(f[n] - f[n - 1]) for n in range(1, len(f))]
found = []
for n in range(2, len(f) - 2):
    m = np.minimum(change[n], change[n + 1])
    hit = (m > limit) & (m > 3 * tiles(f[n + 1] - f[n - 1])) & (np.maximum(around(change[n - 1]), around(change[n + 2])) < m * .5)
    if hit.any():
        y, x = np.argwhere(hit).mean(0)
        found.append((n / fps, int(hit.sum()), int((x + .5) * TW * w0 / W), int((y + .5) * TH * h0 / H), float(m[hit].max())))
print(f"{len(f)} frames read, {len(found)} one-frame flashes")
for t, k, x, y, strength in found:
    print(f"  {t:6.2f} s  {k:3d} tiles around x {x}, y {y}   strength {strength:.0f}")
