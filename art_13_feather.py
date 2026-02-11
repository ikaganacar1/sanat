"""Art 13 – Feather: a quill feather with a central shaft and barbs made of angled lines."""
import numpy as np
import math, colorsys
from matplotlib import pyplot as plt

resolution = (512, 512, 3)
canvas = np.zeros(resolution, dtype=np.uint8)
canvas[:] = [12, 8, 18]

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

# The feather runs from bottom-right to top-left along a gentle curve
shaft_points = []
n_shaft = 200
for i in range(n_shaft):
    t = i / n_shaft
    # Shaft follows a slight S-curve
    sx = int(430 - t * 360)
    sy = int(420 - t * 340 + 30 * math.sin(t * math.pi * 1.5))
    shaft_points.append((sx, sy))

# Draw the central shaft (rachis)
for i in range(len(shaft_points) - 1):
    p1 = shaft_points[i]
    p2 = shaft_points[i + 1]
    angle = math.degrees(math.atan2(p2[0] - p1[0], p2[1] - p1[1]))
    canvas = draw_line(canvas, angle=angle, color=[200, 190, 170],
                       center=p1, thickness=2, length=6)

# Draw barbs branching off the shaft
for i in range(10, len(shaft_points) - 10, 2):
    t = i / len(shaft_points)
    sx, sy = shaft_points[i]

    # Tangent angle of the shaft at this point
    p_prev = shaft_points[max(0, i - 5)]
    p_next = shaft_points[min(len(shaft_points) - 1, i + 5)]
    tangent = math.degrees(math.atan2(p_next[0] - p_prev[0], p_next[1] - p_prev[1]))

    # Barb width varies along the feather (wider in the middle)
    width_factor = math.sin(t * math.pi)
    barb_len = int(30 + 80 * width_factor)

    # Hue shifts along the feather – teal to purple
    hue = 0.45 + 0.2 * t
    sat = 0.5 + 0.3 * width_factor
    val = 0.6 + 0.3 * width_factor
    r, g, b = colorsys.hsv_to_rgb(hue, sat, val)
    color = [int(r * 255), int(g * 255), int(b * 255)]

    # Left barb
    left_angle = tangent + 35 + 10 * (1 - t)
    canvas = draw_line(canvas, angle=left_angle, color=color,
                       center=(sx, sy), thickness=1, length=barb_len)

    # Right barb
    right_angle = tangent - 35 - 10 * (1 - t)
    canvas = draw_line(canvas, angle=right_angle, color=color,
                       center=(sx, sy), thickness=1, length=barb_len)

    # Finer barbules (tiny lines on each barb) for detail in the middle region
    if 0.2 < t < 0.8:
        for j in range(3, barb_len - 2, 6):
            frac = j / barb_len
            # Position along left barb
            l_rad = math.radians(left_angle)
            bx = int(sx + (j - barb_len // 2) * math.sin(l_rad))
            by = int(sy + (j - barb_len // 2) * math.cos(l_rad))
            r2, g2, b2 = colorsys.hsv_to_rgb(hue + 0.05, sat * 0.8, val * 0.7)
            c2 = [int(r2 * 255), int(g2 * 255), int(b2 * 255)]
            canvas = draw_line(canvas, angle=left_angle + 50, color=c2,
                               center=(bx, by), thickness=1, length=8)

# Quill base – a few converging lines at the bottom
for a in range(-8, 9, 2):
    canvas = draw_line(canvas, angle=135 + a, color=[180, 170, 150],
                       center=(440, 430), thickness=1, length=30)

# Bright edge highlight along the shaft
for i in range(20, len(shaft_points) - 20, 4):
    sx, sy = shaft_points[i]
    canvas = draw_line(canvas, angle=0, color=[240, 235, 220],
                       center=(sx - 1, sy - 1), thickness=1, length=3)

plt.imsave("art_output/13_feather.png", canvas)
print("Saved art_output/13_feather.png")
