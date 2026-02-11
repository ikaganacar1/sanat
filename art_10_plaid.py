"""Art 10 – Plaid Fabric: overlapping horizontal and vertical lines with transparency-like blending."""
import numpy as np
import math
from matplotlib import pyplot as plt

resolution = (512, 512, 3)
canvas = np.zeros(resolution, dtype=np.uint8)
canvas[:] = [20, 15, 40]  # dark background

def draw_line_blend(canvas_input, angle=0, color=None, center=None, thickness=1, length=None, alpha=0.5):
    """Like draw_line but blends additively with existing pixels."""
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
                for c in range(3):
                    canvas_input[tx, ty, c] = min(255, int(
                        canvas_input[tx, ty, c] * (1 - alpha) + color[c] * alpha))
    return canvas_input

# Horizontal bands – reds and warm tones
patterns_h = [
    (6, [180, 30, 30], 0.6),
    (3, [220, 80, 40], 0.4),
    (1, [250, 200, 50], 0.3),
]
for spacing_mult, color, alpha in patterns_h:
    spacing = spacing_mult * 12
    for row in range(0, 512, spacing):
        canvas = draw_line_blend(canvas, angle=0, color=color,
                                 center=(row, 256), thickness=spacing_mult * 2,
                                 alpha=alpha)

# Vertical bands – blues and greens
patterns_v = [
    (6, [30, 30, 180], 0.6),
    (3, [40, 160, 100], 0.4),
    (1, [100, 220, 250], 0.3),
]
for spacing_mult, color, alpha in patterns_v:
    spacing = spacing_mult * 12
    for col in range(0, 512, spacing):
        canvas = draw_line_blend(canvas, angle=90, color=color,
                                 center=(256, col), thickness=spacing_mult * 2,
                                 alpha=alpha)

plt.imsave("art_output/10_plaid.png", canvas)
print("Saved art_output/10_plaid.png")
