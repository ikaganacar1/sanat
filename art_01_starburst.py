"""Art 01 – Starburst: lines radiating from the center with a rainbow palette."""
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

num_rays = 72
for i in range(num_rays):
    angle = i * (360 / num_rays)
    r, g, b = colorsys.hsv_to_rgb(i / num_rays, 1.0, 1.0)
    color = [int(r * 255), int(g * 255), int(b * 255)]
    canvas = draw_line(canvas, angle=angle, color=color, thickness=2)

plt.imsave("art_output/01_starburst.png", canvas)
print("Saved art_output/01_starburst.png")
