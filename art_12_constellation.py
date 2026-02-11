"""Art 12 – Constellation: random stars connected by faint lines on a dark sky."""
import numpy as np
import math, random
from matplotlib import pyplot as plt

random.seed(42)

resolution = (512, 512, 3)
canvas = np.zeros(resolution, dtype=np.uint8)
# Dark sky gradient
for row in range(512):
    t = row / 512
    canvas[row, :] = [int(5 + 10 * t), int(5 + 5 * t), int(20 + 15 * (1 - t))]

def draw_line_between(canvas_input, p1, p2, color, thickness=1):
    """Draw a line between two specific points."""
    dy = p2[0] - p1[0]
    dx = p2[1] - p1[1]
    length = int(math.sqrt(dx**2 + dy**2))
    if length == 0:
        return canvas_input
    h, w = canvas_input.shape[:2]
    for i in range(length + 1):
        t = i / length
        x = int(round(p1[0] + t * dy))
        y = int(round(p1[1] + t * dx))
        for tx in range(-(thickness // 2), (thickness // 2) + 1):
            for ty in range(-(thickness // 2), (thickness // 2) + 1):
                nx, ny = x + tx, y + ty
                if 0 <= nx < h and 0 <= ny < w:
                    for c in range(3):
                        canvas_input[nx, ny, c] = min(255, canvas_input[nx, ny, c] + color[c])
    return canvas_input

def draw_star(canvas_input, pos, brightness):
    """Draw a small star glow."""
    h, w = canvas_input.shape[:2]
    size = random.randint(1, 3)
    for dx in range(-size, size + 1):
        for dy in range(-size, size + 1):
            dist = math.sqrt(dx**2 + dy**2)
            if dist <= size:
                nx, ny = pos[0] + dx, pos[1] + dy
                if 0 <= nx < h and 0 <= ny < w:
                    glow = max(0, brightness - int(dist * 40))
                    for c in range(3):
                        canvas_input[nx, ny, c] = min(255, canvas_input[nx, ny, c] + glow)
    return canvas_input

# Generate stars
stars = [(random.randint(20, 492), random.randint(20, 492)) for _ in range(60)]

# Draw connections between nearby stars
for i, s1 in enumerate(stars):
    for j, s2 in enumerate(stars):
        if i >= j:
            continue
        dist = math.sqrt((s1[0] - s2[0])**2 + (s1[1] - s2[1])**2)
        if dist < 120:
            bright = int(30 * (1 - dist / 120))
            canvas = draw_line_between(canvas, s1, s2,
                                       [bright, bright, bright + 10], thickness=1)

# Draw stars on top
for s in stars:
    brightness = random.randint(150, 255)
    canvas = draw_star(canvas, s, brightness)

plt.imsave("art_output/12_constellation.png", canvas)
print("Saved art_output/12_constellation.png")
