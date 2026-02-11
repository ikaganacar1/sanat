"""Art 17 – Moon & Mountains: a crescent moon over a mountain range silhouette."""
import numpy as np
import math, colorsys, random
from matplotlib import pyplot as plt

random.seed(55)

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

# --- Night sky gradient ---
for row in range(350):
    t = row / 350
    r, g, b = colorsys.hsv_to_rgb(0.68 - 0.05 * t, 0.5 + 0.3 * t, 0.08 + 0.12 * (1 - t))
    color = [int(r * 255), int(g * 255), int(b * 255)]
    canvas = draw_line(canvas, angle=0, color=color,
                       center=(row, 256), thickness=1, length=520)

# --- Stars ---
for _ in range(80):
    sr = random.randint(5, 300)
    sc = random.randint(5, 507)
    bright = random.randint(80, 220)
    sz = random.choice([2, 3, 4])
    canvas = draw_line(canvas, angle=0, color=[bright, bright, bright + 20],
                       center=(sr, sc), thickness=1, length=sz)
    canvas = draw_line(canvas, angle=90, color=[bright, bright, bright + 20],
                       center=(sr, sc), thickness=1, length=sz)

# --- Crescent Moon ---
moon_cx, moon_cy = 100, 370
moon_r = 50

# Full moon disc – warm yellow lines radiating
for i in range(180):
    angle = i * 2
    hue = 0.12 + 0.03 * math.sin(angle * 0.05)
    r, g, b = colorsys.hsv_to_rgb(hue, 0.2, 0.95)
    color = [int(r * 255), int(g * 255), int(b * 255)]
    canvas = draw_line(canvas, angle=angle, color=color,
                       center=(moon_cx, moon_cy), thickness=1, length=moon_r * 2)

# Carve out the shadow to make a crescent – dark circle offset
shadow_cx = moon_cx - 12
shadow_cy = moon_cy + 18
shadow_r = moon_r - 5
for i in range(180):
    angle = i * 2
    # Restore sky color
    t = moon_cx / 350
    sr, sg, sb = colorsys.hsv_to_rgb(0.68 - 0.05 * t, 0.5 + 0.3 * t, 0.08 + 0.12 * (1 - t))
    color = [int(sr * 255), int(sg * 255), int(sb * 255)]
    canvas = draw_line(canvas, angle=angle, color=color,
                       center=(shadow_cx, shadow_cy), thickness=1, length=shadow_r * 2)

# Moon glow halo – faint lines around the crescent
for i in range(120):
    angle = i * 3
    rad_a = math.radians(angle)
    dist = moon_r + 10 + random.randint(0, 15)
    gx = int(moon_cx + dist * math.sin(rad_a) * 0.7)
    gy = int(moon_cy + dist * math.cos(rad_a) * 0.7)
    r, g, b = colorsys.hsv_to_rgb(0.13, 0.15, 0.12)
    color = [int(r * 255), int(g * 255), int(b * 255)]
    canvas = draw_line(canvas, angle=angle + 90, color=color,
                       center=(gx, gy), thickness=1, length=random.randint(8, 20))

# --- Mountains ---
# Generate a mountain ridge line using overlapping triangular peaks
def mountain_height(col, peaks):
    """Return height (row from top) at this column given a list of (col, height) peaks."""
    h = 400  # baseline
    for pc, ph in peaks:
        dist = abs(col - pc)
        slope = ph / max(1, 80 + random.random() * 40)
        peak_h = max(0, ph - dist * slope)
        h = min(h, 400 - int(peak_h))
    return h

# Background mountains (darker, farther)
bg_peaks = [(80, 140), (200, 180), (310, 120), (420, 160), (500, 100)]
for col in range(512):
    top = mountain_height(col, bg_peaks)
    for row in range(top, 400):
        t = (row - top) / max(1, 400 - top)
        r, g, b = colorsys.hsv_to_rgb(0.72, 0.3, 0.08 + 0.04 * (1 - t))
        color = [int(r * 255), int(g * 255), int(b * 255)]
        if 0 <= row < 512:
            canvas[row, col] = color

# Foreground mountains (lighter silhouette)
fg_peaks = [(50, 80), (150, 130), (256, 170), (370, 110), (460, 90)]
for col in range(512):
    top = mountain_height(col, fg_peaks)
    top = min(top + 40, 410)  # shift down a bit
    for row in range(top, 420):
        t = (row - top) / max(1, 420 - top)
        r, g, b = colorsys.hsv_to_rgb(0.7, 0.25, 0.05 + 0.06 * (1 - t))
        color = [int(r * 255), int(g * 255), int(b * 255)]
        if 0 <= row < 512:
            canvas[row, col] = color

# Mountain ridge highlight – short lines along the top edge of foreground
for col in range(0, 512, 3):
    top = mountain_height(col, fg_peaks) + 40
    if top < 420:
        canvas = draw_line(canvas, angle=random.randint(-10, 10),
                           color=[50, 45, 65], center=(top, col),
                           thickness=1, length=random.randint(4, 10))

# Snow caps on the tallest peaks
for pc, ph in fg_peaks:
    if ph > 120:
        cap_top = mountain_height(pc, fg_peaks) + 40
        for row_off in range(12):
            width = max(2, 30 - row_off * 3)
            bright = 180 - row_off * 10
            canvas = draw_line(canvas, angle=random.randint(-5, 5),
                               color=[bright, bright, bright + 10],
                               center=(cap_top + row_off, pc),
                               thickness=1, length=width)

# --- Lake / ground reflection ---
for row in range(415, 512):
    t = (row - 415) / 97
    r, g, b = colorsys.hsv_to_rgb(0.6, 0.3 + 0.2 * (1 - t), 0.06 + 0.06 * (1 - t))
    color = [int(r * 255), int(g * 255), int(b * 255)]
    wobble = math.sin(row * 0.5) * 3
    canvas = draw_line(canvas, angle=wobble, color=color,
                       center=(row, 256), thickness=1, length=520)

# Moon reflection in water
for row in range(420, 470):
    t = (row - 420) / 50
    brightness = 0.3 * (1 - t)
    r, g, b = colorsys.hsv_to_rgb(0.12, 0.15, brightness)
    color = [int(r * 255), int(g * 255), int(b * 255)]
    wobble = math.sin(row * 0.8) * 8
    canvas = draw_line(canvas, angle=wobble, color=color,
                       center=(row, 370), thickness=1, length=int(40 * (1 - t)))

plt.imsave("art_output/17_moon_mountains.png", canvas)
print("Saved art_output/17_moon_mountains.png")
