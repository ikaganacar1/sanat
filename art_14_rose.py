"""Art 14 – Rose: a blooming rose built from layered petal arcs and a stem."""
import numpy as np
import math, colorsys
from matplotlib import pyplot as plt

resolution = (512, 512, 3)
canvas = np.zeros(resolution, dtype=np.uint8)
canvas[:] = [8, 12, 6]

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

bloom_cx, bloom_cy = 220, 256

# --- Stem ---
for i in range(120):
    t = i / 120
    sx = int(bloom_cx + 20 + t * 260)
    sy = int(bloom_cy + 10 * math.sin(t * math.pi * 2.5))
    tangent = math.degrees(math.atan2(10 * math.pi * 2.5 * math.cos(t * math.pi * 2.5) / 120, 260 / 120))
    canvas = draw_line(canvas, angle=tangent + 90, color=[40, 110, 35],
                       center=(sx, sy), thickness=3, length=6)

# Thorns on the stem
for ti in [0.25, 0.5, 0.7]:
    tx_pos = int(bloom_cx + 20 + ti * 260)
    ty_pos = int(bloom_cy + 10 * math.sin(ti * math.pi * 2.5))
    canvas = draw_line(canvas, angle=30, color=[60, 90, 30],
                       center=(tx_pos, ty_pos - 8), thickness=1, length=16)

# --- Leaves ---
for leaf_t, leaf_side in [(0.35, -1), (0.6, 1)]:
    lx = int(bloom_cx + 20 + leaf_t * 260)
    ly = int(bloom_cy + 10 * math.sin(leaf_t * math.pi * 2.5)) + leaf_side * 15
    # Leaf built from short lines fanning out
    for j in range(30):
        la = -30 + j * 2
        leaf_len = int(20 + 25 * math.sin((j / 30) * math.pi))
        brightness = 0.4 + 0.3 * math.sin((j / 30) * math.pi)
        r, g, b = colorsys.hsv_to_rgb(0.3, 0.8, brightness)
        color = [int(r * 255), int(g * 255), int(b * 255)]
        canvas = draw_line(canvas, angle=la + leaf_side * 60, color=color,
                           center=(lx + leaf_side * j, ly + leaf_side * j // 2),
                           thickness=1, length=leaf_len)
    # Leaf vein
    canvas = draw_line(canvas, angle=leaf_side * 60 - 15, color=[30, 80, 25],
                       center=(lx + leaf_side * 15, ly + leaf_side * 8),
                       thickness=1, length=40)

# --- Petals ---
# Multiple layers of petals, inner ones darker/smaller, outer ones brighter/larger
petal_layers = [
    # (radius, n_petals, arc_span, petal_length, hue, sat, val, rotation_offset)
    (80, 7, 140, 70, 0.95, 0.7, 0.85, 0),
    (60, 6, 120, 55, 0.97, 0.75, 0.75, 15),
    (40, 5, 100, 40, 0.98, 0.8, 0.65, 8),
    (20, 4, 80, 25, 0.99, 0.85, 0.50, 20),
]

for radius, n_petals, arc_span, petal_len, hue, sat, val, rot_off in petal_layers:
    for p in range(n_petals):
        base_angle = rot_off + p * (360 / n_petals)
        rad_a = math.radians(base_angle)
        # Petal center sits on a circle around the bloom center
        px = int(bloom_cx + radius * 0.4 * math.sin(rad_a))
        py = int(bloom_cy + radius * 0.4 * math.cos(rad_a))

        # Each petal is an arc of short lines
        n_segments = 40
        for s in range(n_segments):
            frac = s / n_segments
            arc_angle = base_angle - arc_span / 2 + frac * arc_span
            seg_rad = math.radians(arc_angle)
            sx = int(px + radius * math.sin(seg_rad))
            sy = int(py + radius * math.cos(seg_rad))

            # Color varies along petal arc – lighter at edges
            edge_dist = abs(frac - 0.5) * 2
            pv = val + 0.15 * edge_dist
            ps = sat - 0.15 * edge_dist
            r, g, b = colorsys.hsv_to_rgb(hue % 1.0, max(0, ps), min(1, pv))
            color = [int(r * 255), int(g * 255), int(b * 255)]

            # Line tangent to the arc
            canvas = draw_line(canvas, angle=arc_angle + 90, color=color,
                               center=(sx, sy), thickness=2, length=petal_len // 3)

# --- Center of the rose – dense dark lines ---
for i in range(90):
    angle = i * 4
    r, g, b = colorsys.hsv_to_rgb(0.08, 0.9, 0.35 + 0.1 * math.sin(angle * 0.1))
    color = [int(r * 255), int(g * 255), int(b * 255)]
    canvas = draw_line(canvas, angle=angle, color=color,
                       center=(bloom_cx, bloom_cy), thickness=1, length=18)

# Center highlight
canvas = draw_line(canvas, angle=30, color=[220, 180, 160],
                   center=(bloom_cx - 3, bloom_cy - 3), thickness=2, length=6)

plt.imsave("art_output/14_rose.png", canvas)
print("Saved art_output/14_rose.png")
