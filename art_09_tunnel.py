"""Art 09 – Tunnel: concentric squares made of lines creating a depth illusion."""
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
n_rings = 25

for i in range(n_rings):
    t = i / n_rings
    size = int(20 + (230 * t))
    rotation = i * 3.5  # each ring slightly rotated

    hue = (t * 0.7 + 0.6) % 1.0
    val = 0.4 + 0.6 * (1 - t)
    r, g, b = colorsys.hsv_to_rgb(hue, 0.8, val)
    color = [int(r * 255), int(g * 255), int(b * 255)]
    thick = max(1, 3 - i // 10)

    # Draw four sides of a rotated square
    for side in range(4):
        angle = rotation + side * 90
        rad = math.radians(angle)
        # offset the center to the edge of the square
        perp_rad = math.radians(angle + 90)
        edge_x = int(cx + size * math.sin(perp_rad))
        edge_y = int(cy + size * math.cos(perp_rad))
        canvas = draw_line(canvas, angle=angle, color=color,
                           center=(edge_x, edge_y), thickness=thick, length=size * 2)

# Vanishing point accent lines from corners
for corner_angle in [45, 135, 225, 315]:
    canvas = draw_line(canvas, angle=corner_angle, color=[60, 60, 80],
                       center=(cx, cy), thickness=1)

plt.imsave("art_output/09_tunnel.png", canvas)
print("Saved art_output/09_tunnel.png")
