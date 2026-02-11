"""Art 07 – Horizon: layered horizontal lines creating an abstract sunset."""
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

# Sky – warm gradient bands
for i in range(0, 260, 2):
    t = i / 260
    # hue goes from deep blue (0.65) to orange-red (0.05)
    hue = 0.65 - t * 0.60
    sat = 0.7 + 0.3 * t
    val = 0.3 + 0.7 * t
    r, g, b = colorsys.hsv_to_rgb(hue % 1.0, sat, val)
    color = [int(r * 255), int(g * 255), int(b * 255)]
    wobble = math.sin(i * 0.15) * 1.5
    canvas = draw_line(canvas, angle=wobble, color=color,
                       center=(i, 256), thickness=2, length=520)

# Sun – bright lines near the horizon
for i in range(20):
    angle = (i - 10) * 0.3
    intensity = 1.0 - abs(i - 10) / 10
    r, g, b = colorsys.hsv_to_rgb(0.1, 0.3 * (1 - intensity), intensity)
    color = [int(r * 255), int(g * 255), int(b * 255)]
    canvas = draw_line(canvas, angle=angle, color=color,
                       center=(240, 256), thickness=3, length=120)

# Water – reflected bands
for i in range(260, 512, 2):
    t = (i - 260) / 252
    hue = 0.55 + t * 0.1
    sat = 0.6
    val = 0.5 - t * 0.35
    r, g, b = colorsys.hsv_to_rgb(hue, sat, val)
    color = [int(r * 255), int(g * 255), int(b * 255)]
    wobble = math.sin(i * 0.3) * 3
    canvas = draw_line(canvas, angle=wobble, color=color,
                       center=(i, 256), thickness=2, length=520)

plt.imsave("art_output/07_horizon.png", canvas)
print("Saved art_output/07_horizon.png")
