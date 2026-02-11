"""Art 16 – Jellyfish: a glowing jellyfish with a bell and flowing tentacles."""
import numpy as np
import math, colorsys, random
from matplotlib import pyplot as plt

random.seed(99)

resolution = (512, 512, 3)
canvas = np.zeros(resolution, dtype=np.uint8)
# Deep ocean gradient
for row in range(512):
    t = row / 512
    canvas[row, :] = [int(2 + 8 * t), int(5 + 15 * t), int(25 + 30 * (1 - t))]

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

bell_cx, bell_cy = 180, 256
bell_w = 90
bell_h = 70

# --- Bell (dome) ---
# Built from horizontal arc segments stacked vertically
for row_off in range(-bell_h, 10):
    t = (row_off + bell_h) / (bell_h + 10)
    # Width of the bell at this height (elliptical top, flared bottom)
    if row_off < 0:
        w_here = bell_w * math.sqrt(1 - (row_off / bell_h) ** 2)
    else:
        w_here = bell_w + row_off * 3  # slight flare at the rim

    row_pos = bell_cx + row_off

    # Glow intensity – brighter at top
    val = 0.5 + 0.4 * (1 - t)
    hue = 0.78 + 0.08 * math.sin(t * math.pi * 3)
    sat = 0.4 + 0.3 * t
    r, g, b = colorsys.hsv_to_rgb(hue % 1.0, sat, val)
    color = [int(r * 255), int(g * 255), int(b * 255)]

    canvas = draw_line(canvas, angle=0, color=color,
                       center=(row_pos, bell_cy), thickness=1, length=int(w_here * 2))

# Bell dome outline – arc of short tangent lines
for i in range(100):
    frac = i / 100
    theta = math.pi * frac  # half-circle for the dome
    ox = int(bell_cx - bell_h * math.cos(theta))
    oy = int(bell_cy + bell_w * math.sin(theta) * (1 if frac < 0.5 else 1))
    # Mirror for both sides
    for side in [1, -1]:
        px = ox
        py = int(bell_cy + side * bell_w * math.sin(theta))
        tang = math.degrees(theta) + 90
        r, g, b = colorsys.hsv_to_rgb(0.8, 0.3, 0.85)
        color = [int(r * 255), int(g * 255), int(b * 255)]
        canvas = draw_line(canvas, angle=tang, color=color,
                           center=(px, py), thickness=1, length=8)

# Internal bell patterns – radial lines from top
for i in range(40):
    angle = 160 + i * (220 / 40)
    hue = 0.75 + 0.1 * (i / 40)
    r, g, b = colorsys.hsv_to_rgb(hue % 1.0, 0.6, 0.7)
    color = [int(r * 255), int(g * 255), int(b * 255)]
    canvas = draw_line(canvas, angle=angle, color=color,
                       center=(bell_cx - 20, bell_cy), thickness=1, length=50)

# Overwrite top of bell for dome highlight
for i in range(30):
    angle = i * 12
    r, g, b = colorsys.hsv_to_rgb(0.78, 0.15, 0.95)
    color = [int(r * 255), int(g * 255), int(b * 255)]
    canvas = draw_line(canvas, angle=angle, color=color,
                       center=(bell_cx - 40, bell_cy - 5), thickness=1, length=20)

# --- Tentacles ---
n_tentacles = 9
tentacle_starts = []
for i in range(n_tentacles):
    frac = (i + 0.5) / n_tentacles
    ty = int(bell_cy - bell_w + frac * bell_w * 2)
    tentacle_starts.append((bell_cx + 10, ty))

for ti, (ts_r, ts_c) in enumerate(tentacle_starts):
    t_len = random.randint(120, 250)
    phase = random.random() * math.pi * 2
    amplitude = 15 + random.random() * 25
    freq = 0.03 + random.random() * 0.02

    for j in range(t_len):
        t = j / t_len
        tr = ts_r + j
        tc = int(ts_c + amplitude * math.sin(phase + j * freq) +
                 (ti - n_tentacles // 2) * t * 12)

        # Fade out along tentacle
        val = 0.7 * (1 - t * 0.7)
        hue = (0.75 + 0.15 * t + ti * 0.02) % 1.0
        sat = 0.5 + 0.3 * (1 - t)
        r, g, b = colorsys.hsv_to_rgb(hue, sat, val)
        color = [int(r * 255), int(g * 255), int(b * 255)]

        # Tangent of the wave
        wave_deriv = amplitude * freq * math.cos(phase + j * freq)
        tang_angle = math.degrees(math.atan2(wave_deriv, 1))

        canvas = draw_line(canvas, angle=tang_angle, color=color,
                           center=(tr, tc), thickness=max(1, int(2 * (1 - t))),
                           length=max(3, int(6 * (1 - t))))

# --- Ambient glow around the jellyfish ---
for i in range(60):
    angle = i * 6
    rad_a = math.radians(angle)
    dist = 110 + random.randint(0, 30)
    gx = int(bell_cx - 10 + dist * math.sin(rad_a) * 0.6)
    gy = int(bell_cy + dist * math.cos(rad_a))
    r, g, b = colorsys.hsv_to_rgb(0.78, 0.2, 0.15)
    color = [int(r * 255), int(g * 255), int(b * 255)]
    canvas = draw_line(canvas, angle=angle + 90, color=color,
                       center=(gx, gy), thickness=1, length=random.randint(10, 30))

# --- Small particles floating ---
for _ in range(50):
    pr = random.randint(10, 502)
    pc = random.randint(10, 502)
    canvas = draw_line(canvas, angle=random.randint(0, 180),
                       color=[30, 50, 60], center=(pr, pc),
                       thickness=1, length=random.randint(2, 5))

plt.imsave("art_output/16_jellyfish.png", canvas)
print("Saved art_output/16_jellyfish.png")
