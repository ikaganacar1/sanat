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
        length = int(math.sqrt(h**2 + w**2))  # full diagonal

    rad = math.radians(angle)
    dx = math.cos(rad)
    dy = math.sin(rad)

    half = length // 2
    for i in range(-half, half):
        x = int(round(center[0] + i * dy))
        y = int(round(center[1] + i * dx))
        for t in range(-(thickness // 2), (thickness // 2) + 1):
            # thicken perpendicular to the line
            tx = int(round(x + t * dx))
            ty = int(round(y - t * dy))
            if 0 <= tx < h and 0 <= ty < w:
                canvas_input[tx, ty] = color

    return canvas_input

# 0° = horizontal line through center
canvas = draw_line(canvas, angle=0, color=[255, 0, 0], thickness=3)

# 45° = diagonal top-left to bottom-right
canvas = draw_line(canvas, angle=45, color=[0, 255, 0], thickness=3)

# 90° = vertical line through center
canvas = draw_line(canvas, angle=90, color=[0, 0, 255], thickness=3)

# 135° = diagonal top-right to bottom-left
canvas = draw_line(canvas, angle=135, color=[255, 255, 0], thickness=3)

# Custom center
canvas = draw_line(canvas, angle=30, color=[255, 0, 255], center=(100, 100), thickness=2)

plt.imshow(canvas, interpolation='nearest')
plt.show()