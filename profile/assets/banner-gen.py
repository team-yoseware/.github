# Provisional pixel-art banner: yosegi marquetry panels with the site's kitsune in the center.
import re, sys
P = 8                      # pixel size
W, H = 160, 40             # banner in cells (1280x320)
WOOD = [("#efe3c8", "#127a6f"), ("#e6cfa2", "#6b4a2f"), ("#f3e8d0", "#e2a13c"),
        ("#e6cfa2", "#3fb5aa"), ("#efe3c8", "#8a5a36")]
SEAM = "#241b17"

def ichimatsu(x, y): return ((x // 4) + (y // 4)) % 2
def yabane(x, y):
    c = x // 10; o = x % 10 if c % 2 == 0 else 9 - x % 10
    return ((y + o) // 5) % 2
def uroko(x, y):
    t = y % 8; xx = (x + (4 if (y // 8) % 2 else 0)) % 8
    return abs(xx - 3.5) <= t / 2
def hishi(x, y): return abs(x % 8 - 3.5) + abs(y % 8 - 3.5) <= 3
def shima(x, y): return x % 4 < 2
PATTERNS = [ichimatsu, yabane, uroko, hishi, shima, hishi, uroko, yabane]

cells = {}
pw = W // len(PATTERNS)
for i, pat in enumerate(PATTERNS):
    a, b = WOOD[i % len(WOOD)]
    for x in range(pw):
        for y in range(H):
            gx = i * pw + x
            cells[(gx, y)] = SEAM if x == 0 else (b if pat(x, y) else a)

# pixel disc behind the logo (cells), dark rim + cream fill
CX, CY, R = 79.5, 19.5, 19.6
for x in range(W):
    for y in range(H):
        d = ((x - CX) ** 2 + (y - CY) ** 2) ** 0.5
        if d <= R - 1.2: cells[(x, y)] = "#f6efe0"
        elif d <= R: cells[(x, y)] = SEAM

# member colors as a thin top strip, like the 88x31 badge
for x in range(W):
    cells[(x, 0)] = ["#5c82f5", "#24b88e", "#df9e26", "#9466f2"][x * 4 // W]

out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*P}" height="{H*P}" viewBox="0 0 {W} {H}" shape-rendering="crispEdges">']
for (x, y), c in sorted(cells.items(), key=lambda k: (k[0][1], k[0][0])):
    out.append(f'<rect x="{x}" y="{y}" width="1" height="1" fill="{c}"/>')
out.append("</svg>")
open(sys.argv[2], "w").write("\n".join(out))
