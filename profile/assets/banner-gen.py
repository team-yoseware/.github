# Provisional pixel-art banner: yosegi marquetry panels with the site's kitsune in the center.
import re, sys
P = 8                      # pixel size
W, H = 160, 40             # banner in cells (1280x320)
WOOD = [("#e9d6ae", "#8a5a36"), ("#d9b98a", "#4f3523"), ("#f1e4c8", "#a5573a"),
        ("#cfa774", "#2f2233"), ("#e2c79b", "#6b4a2f")]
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

# center plaque for the kitsune
px0, py0, pw_, ph_ = 60, 6, 40, 28
for x in range(px0, px0 + pw_):
    for y in range(py0, py0 + ph_):
        edge = x in (px0, px0 + pw_ - 1) or y in (py0, py0 + ph_ - 1)
        cells[(x, y)] = SEAM if edge else "#5b4334"

# kitsune from logo.svg (viewBox 15 4 30 24), 1 cell per unit
svg = open(sys.argv[1]).read()
for fill, d in re.findall(r'fill="(#[0-9a-f]+)" d="([^"]+)"', svg):
    for m in re.finditer(r'M(\d+) (\d+)h(\d+)v(\d+)h-\d+z', d):
        x, y, w, h = map(int, m.groups())
        for dx in range(w):
            for dy in range(h):
                cells[(px0 + 5 + x - 15 + dx, py0 + 2 + y - 4 + dy)] = fill

# member colors as a thin top strip, like the 88x31 badge
for x in range(W):
    cells[(x, 0)] = ["#5c82f5", "#24b88e", "#df9e26", "#9466f2"][x * 4 // W]

out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*P}" height="{H*P}" viewBox="0 0 {W} {H}" shape-rendering="crispEdges">']
for (x, y), c in sorted(cells.items(), key=lambda k: (k[0][1], k[0][0])):
    out.append(f'<rect x="{x}" y="{y}" width="1" height="1" fill="{c}"/>')
out.append("</svg>")
open(sys.argv[2], "w").write("\n".join(out))
