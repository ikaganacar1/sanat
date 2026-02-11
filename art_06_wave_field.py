"""Art 06 – Wave Field: a grid of short lines whose angle follows a sine wave."""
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

step = 18
for row in range(step, 512, step):
    for col in range(step, 512, step):
        wave = math.sin(row * 0.02) * math.cos(col * 0.025)
        angle = wave * 90
        brightness = 0.5 + 0.5 * wave
        r, g, b = colorsys.hsv_to_rgb(0.58, 0.3 + 0.7 * abs(wave), 0.4 + 0.6 * brightness)
        color = [int(r * 255), int(g * 255), int(b * 255)]
        canvas = draw_line(canvas, angle=angle, color=color,
                           center=(row, col), thickness=2, length=14)

plt.imsave("art_output/06_wave_field.png", canvas)
print("Saved art_output/06_wave_field.png")
