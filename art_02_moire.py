"""Art 02 – Moiré Interference: two offset starbursts creating an optical pattern."""
import numpy as np
import math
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

# First starburst – cyan, centered slightly left
for i in range(60):
    angle = i * 6
    canvas = draw_line(canvas, angle=angle, color=[0, 200, 220], center=(256, 230), thickness=1)

# Second starburst – magenta, centered slightly right
for i in range(60):
    angle = i * 6
    canvas = draw_line(canvas, angle=angle, color=[220, 0, 180], center=(256, 282), thickness=1)

plt.imsave("art_output/02_moire.png", canvas)
print("Saved art_output/02_moire.png")
