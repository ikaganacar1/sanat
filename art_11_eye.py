"""Art 11 – Eye: an abstract eye shape built entirely from lines."""
import numpy as np
import math, colorsys
from matplotlib import pyplot as plt

resolution = (512, 512, 3)
canvas = np.zeros(resolution, dtype=np.uint8)
canvas[:] = [10, 5, 15]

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

# Iris – dense radial lines from center
for i in range(180):
    angle = i * 2
    rad_a = math.radians(angle)
    dist = 60
    px = int(cx + dist * 0.3 * math.sin(rad_a))
    py = int(cy + dist * 0.3 * math.cos(rad_a))
    hue = (0.55 + 0.15 * math.sin(angle * 0.05)) % 1.0
    r, g, b = colorsys.hsv_to_rgb(hue, 0.9, 0.8)
    color = [int(r * 255), int(g * 255), int(b * 255)]
    canvas = draw_line(canvas, angle=angle, color=color,
                       center=(cx, cy), thickness=1, length=120)

# Pupil – dark lines overwriting center
for i in range(90):
    angle = i * 4
    canvas = draw_line(canvas, angle=angle, color=[5, 2, 8],
                       center=(cx, cy), thickness=2, length=40)

# Pupil highlight
canvas = draw_line(canvas, angle=45, color=[255, 255, 255],
                   center=(cx - 12, cy - 10), thickness=3, length=14)

# Eyelid curves – arcs of short lines
for i in range(80):
    t = (i / 80) * math.pi
    # Upper lid
    ux = int(cx - 60 * math.sin(t))
    uy = int(cy - 200 + 200 * math.cos(t) + 60 * math.sin(t))
    canvas = draw_line(canvas, angle=math.degrees(t) + 90, color=[200, 180, 160],
                       center=(ux, uy), thickness=2, length=10)
    # Lower lid
    lx = int(cx + 60 * math.sin(t))
    ly = int(cy + 200 - 200 * math.cos(t) - 60 * math.sin(t))
    canvas = draw_line(canvas, angle=math.degrees(t) + 90, color=[200, 180, 160],
                       center=(lx, ly), thickness=2, length=10)

# Radiating lash lines
for i in range(24):
    angle = 150 + i * (60 / 24)
    rad_a = math.radians(angle)
    lash_x = int(cx + 110 * math.sin(rad_a))
    lash_y = int(cy - 50 + 110 * math.cos(rad_a))
    canvas = draw_line(canvas, angle=angle + 90, color=[220, 200, 180],
                       center=(lash_x, lash_y), thickness=1, length=25)

plt.imsave("art_output/11_eye.png", canvas)
print("Saved art_output/11_eye.png")
