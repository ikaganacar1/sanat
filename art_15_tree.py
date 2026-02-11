"""Art 15 – Tree: a lone tree with trunk, branches, and leaf clusters, all from lines."""
import numpy as np
import math, colorsys, random
from matplotlib import pyplot as plt

random.seed(77)

resolution = (512, 512, 3)
canvas = np.zeros(resolution, dtype=np.uint8)
# Night sky gradient
for row in range(512):
    t = row / 512
    canvas[row, :] = [int(8 + 15 * (1 - t)), int(10 + 10 * (1 - t)), int(30 + 20 * (1 - t))]

def draw_line(canvas_input, angle=0, color=None, center=None, thickness=1, length=None):
    if color is None:
        color = [255, 255, 255]
    h, w = canvas_input.shape[:2]
    if center is None:
        center = (h // 2, w // 2)
    if length is None:
        length = int(math.sqrt(h**2 + w**2))
    rad = math.radians(angle)
    dx = math.cos(rad)
    dy = math.sin(rad)
    half = length // 2
    for i in range(-half, half):
        x = int(round(center[0] + i * dy))
        y = int(round(center[1] + i * dx))
        for t in range(-(thickness // 2), (thickness // 2) + 1):
            tx = int(round(x + t * dx))
            ty = int(round(y - t * dy))
            if 0 <= tx < h and 0 <= ty < w:
                canvas_input[tx, ty] = color
    return canvas_input

# Ground
for row in range(400, 512):
    t = (row - 400) / 112
    r, g, b = colorsys.hsv_to_rgb(0.28, 0.5 + 0.3 * t, 0.12 + 0.08 * (1 - t))
    color = [int(r * 255), int(g * 255), int(b * 255)]
    wobble = math.sin(row * 0.4) * 2
    canvas = draw_line(canvas, angle=wobble, color=color,
                       center=(row, 256), thickness=1, length=520)

trunk_base = (400, 256)
trunk_top = (240, 256)

# --- Trunk ---
for i in range(80):
    t = i / 80
    tx = int(trunk_base[0] - t * (trunk_base[0] - trunk_top[0]))
    ty = int(trunk_base[1] + 5 * math.sin(t * 4))
    thick = int(8 - t * 5)
    bark_v = 0.2 + 0.08 * math.sin(i * 0.7)
    r, g, b = colorsys.hsv_to_rgb(0.07, 0.6, bark_v)
    color = [int(r * 255), int(g * 255), int(b * 255)]
    canvas = draw_line(canvas, angle=2 * math.sin(t * 3), color=color,
                       center=(tx, ty), thickness=max(1, thick), length=12)

# Bark texture – short horizontal lines on trunk
for i in range(30):
    t = random.random()
    bx = int(trunk_base[0] - t * (trunk_base[0] - trunk_top[0]))
    by = int(256 + random.randint(-3, 3))
    canvas = draw_line(canvas, angle=random.randint(-15, 15), color=[45, 30, 20],
                       center=(bx, by), thickness=1, length=random.randint(4, 10))

# --- Branches ---
branches = []
branch_configs = [
    # (start_row, start_col, angle, length, sub_branches)
    (270, 256, 120, 80, 3),
    (280, 256, 60, 70, 2),
    (300, 258, 140, 60, 2),
    (290, 254, 40, 65, 3),
    (260, 255, 100, 55, 2),
    (250, 257, 80, 50, 2),
    (310, 256, 155, 50, 1),
    (310, 256, 25, 55, 1),
]

for start_r, start_c, angle, blen, n_sub in branch_configs:
    rad = math.radians(angle)
    # Draw branch
    for i in range(blen):
        t = i / blen
        bx = int(start_r - i * math.sin(rad) * 0.8)
        by = int(start_c + i * math.cos(rad) * 0.8)
        thick = max(1, int(3 * (1 - t)))
        r, g, b = colorsys.hsv_to_rgb(0.07, 0.5, 0.25 - 0.08 * t)
        color = [int(r * 255), int(g * 255), int(b * 255)]
        canvas = draw_line(canvas, angle=angle + 5 * math.sin(t * 4),
                           color=color, center=(bx, by), thickness=thick, length=5)
    # Endpoint for leaf cluster
    end_r = int(start_r - blen * math.sin(rad) * 0.8)
    end_c = int(start_c + blen * math.cos(rad) * 0.8)
    branches.append((end_r, end_c, n_sub))

    # Sub-branches
    for s in range(n_sub):
        sub_angle = angle + random.randint(-40, 40)
        sub_len = blen // 2 + random.randint(-10, 10)
        mid_r = int(start_r - (blen * 0.5 + s * 8) * math.sin(rad) * 0.8)
        mid_c = int(start_c + (blen * 0.5 + s * 8) * math.cos(rad) * 0.8)
        sub_rad = math.radians(sub_angle)
        se_r = int(mid_r - sub_len * math.sin(sub_rad) * 0.6)
        se_c = int(mid_c + sub_len * math.cos(sub_rad) * 0.6)
        for i in range(sub_len):
            t = i / sub_len
            bx = int(mid_r - i * math.sin(sub_rad) * 0.6)
            by = int(mid_c + i * math.cos(sub_rad) * 0.6)
            r, g, b = colorsys.hsv_to_rgb(0.07, 0.5, 0.2 - 0.05 * t)
            color = [int(r * 255), int(g * 255), int(b * 255)]
            canvas = draw_line(canvas, angle=sub_angle, color=color,
                               center=(bx, by), thickness=1, length=4)
        branches.append((se_r, se_c, 0))

# --- Leaf clusters – dense short lines at branch tips ---
for (lr, lc, _) in branches:
    n_leaves = random.randint(25, 50)
    for _ in range(n_leaves):
        la = random.randint(0, 360)
        lr2 = lr + random.randint(-20, 20)
        lc2 = lc + random.randint(-20, 20)
        hue = 0.25 + random.random() * 0.15
        val = 0.25 + random.random() * 0.35
        r, g, b = colorsys.hsv_to_rgb(hue, 0.7, val)
        color = [int(r * 255), int(g * 255), int(b * 255)]
        canvas = draw_line(canvas, angle=la, color=color,
                           center=(lr2, lc2), thickness=1, length=random.randint(5, 14))

# --- A few stars in the sky ---
for _ in range(40):
    sr = random.randint(10, 380)
    sc = random.randint(10, 502)
    brightness = random.randint(100, 240)
    canvas = draw_line(canvas, angle=0, color=[brightness, brightness, brightness + 15],
                       center=(sr, sc), thickness=1, length=2)
    canvas = draw_line(canvas, angle=90, color=[brightness, brightness, brightness + 15],
                       center=(sr, sc), thickness=1, length=2)

plt.imsave("art_output/15_tree.png", canvas)
print("Saved art_output/15_tree.png")
