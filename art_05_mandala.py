"""Art 05 – Mandala: concentric rings of rotated line patterns."""
import numpy as np
import math, colorsys
from matplotlib import pyplot as plt

resolution = (512, 512, 3)
canvas = np.zeros(resolution, dtype=np.uint8)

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

cx, cy = 256, 256
rings = [40, 80, 120, 160, 200]
petals_per_ring = [6, 12, 18, 24, 30]

for ri, (radius, n_petals) in enumerate(zip(rings, petals_per_ring)):
    hue_base = ri / len(rings)
    for p in range(n_petals):
        theta = (360 / n_petals) * p
        rad = math.radians(theta)
        px = int(cx + radius * math.sin(rad))
        py = int(cy + radius * math.cos(rad))
        seg_len = 30 + ri * 10
        r, g, b = colorsys.hsv_to_rgb((hue_base + p / n_petals * 0.15) % 1.0, 0.8, 1.0)
        color = [int(r * 255), int(g * 255), int(b * 255)]
        canvas = draw_line(canvas, angle=theta, color=color,
                           center=(px, py), thickness=2, length=seg_len)
        canvas = draw_line(canvas, angle=theta + 90, color=color,
                           center=(px, py), thickness=1, length=seg_len // 2)

plt.imsave("art_output/05_mandala.png", canvas)
print("Saved art_output/05_mandala.png")
