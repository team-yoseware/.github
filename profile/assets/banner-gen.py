# Banner drawn on the logo's own pixel grid (128 px tall logo, 5-color palette).
# Usage: banner2.py logo.png out.png
import sys, math
from PIL import Image

WHITE, DARK, ORANGE, LIGHT, INK = "#ffffff", "#0f7871", "#e8a33c", "#3fb8af", "#0e1116"
PAL = [WHITE, DARK, ORANGE, LIGHT, INK]
W, H, SCALE = 640, 160, 3

def rgb(h): return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))

# --- yosegi motifs, small and detailed -------------------------------------
def ichimatsu(x, y): return ((x // 6) + (y // 6)) % 2 == 0
def yabane(x, y):
    c = x // 12; o = x % 12 if c % 2 == 0 else 11 - x % 12
    return ((y + o) // 6) % 2 == 0
def uroko(x, y):
    t = y % 12; xx = (x + (6 if (y // 12) % 2 else 0)) % 12
    return abs(xx - 5.5) <= t / 2
def hishi(x, y): return abs(x % 12 - 5.5) + abs(y % 12 - 5.5) <= 4
def seigaiha(x, y):
    r = y // 8; val = None
    for rr in (r - 1, r, r + 1):
        cy = rr * 8 + 8; off = 8 if rr % 2 else 0
        for k in range(-1, W // 16 + 2):
            cx = k * 16 + off
            d = math.hypot(x - cx, y - cy)
            if d < 8.5 and y <= cy: val = int(d / 2.2) % 2 == 0
    return bool(val)
def asanoha(x, y):
    # star-and-hemp: diagonals + verticals on a 16 grid
    a, b = x % 16, y % 16
    return a in (0, 1) or b in (0, 1) or abs(a - b) <= 0 or abs(a + b - 15) <= 0

PANELS = [  # (motif, background, ink)
    (asanoha, WHITE, LIGHT), (yabane, ORANGE, WHITE), (seigaiha, DARK, LIGHT),
    (ichimatsu, WHITE, DARK), (uroko, LIGHT, DARK), (seigaiha, ORANGE, WHITE),
    (hishi, DARK, ORANGE), (asanoha, WHITE, LIGHT),
]
grid = [[WHITE] * W for _ in range(H)]
pw = W // len(PANELS)
for i, (f, bg, ink) in enumerate(PANELS):
    for x in range(pw):
        for y in range(H):
            grid[y][i * pw + x] = ink if f(x, y) else bg
    # frame like the logo: ink outline + white gap
    for y in range(H):
        for dx, col in ((0, INK), (1, WHITE), (pw - 2, WHITE), (pw - 1, INK)):
            grid[y][i * pw + dx] = col

# --- disc behind the logo: white with ink rim ------------------------------
cx, cy, R = W / 2 - 0.5, H / 2 - 0.5, 74
for y in range(H):
    for x in range(W):
        d = math.hypot(x - cx, y - cy)
        if d <= R - 3: grid[y][x] = WHITE
        elif d <= R - 2: grid[y][x] = INK
        elif d <= R: grid[y][x] = WHITE
        elif d <= R + 1: grid[y][x] = INK

# --- logo, snapped to its native 128 grid and the 5-color palette ---------
logo = Image.open(sys.argv[1]).convert("RGB").resize((128, 128), Image.NEAREST)
def nearest(c): return min(PAL, key=lambda p: sum((a - b) ** 2 for a, b in zip(c, rgb(p))))
ox, oy = (W - 128) // 2, (H - 128) // 2
lp = logo.load()
for y in range(128):
    for x in range(128):
        if math.hypot(x - 63.5, y - 63.5) < 66:
            grid[oy + y][ox + x] = nearest(lp[x, y])

# member colors strip on top, like the 88x31 badge
for x in range(W):
    for y in range(3):
        grid[y][x] = ["#5c82f5", "#24b88e", "#df9e26", "#9466f2"][x * 4 // W]
for x in range(W): grid[3][x] = INK

img = Image.new("RGB", (W, H))
img.putdata([rgb(c) for row in grid for c in row])
img.resize((W * SCALE, H * SCALE), Image.NEAREST).save(sys.argv[2])
