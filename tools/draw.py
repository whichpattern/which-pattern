"""Draws every picture in assets/. Needs Pillow.

    python3 tools/draw.py                 everything
    python3 tools/draw.py sliding-window  one
"""
import heapq
import sys
from collections import deque
from pathlib import Path

from PIL import Image, ImageColor, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent.parent / "assets"
W, H, S = 760, 340, 2  # size of an animation, and how much larger it is drawn

BG, CARD, LINE = "#11151F", "#1D2433", "#38445C"
INK, DIM = "#EEF2FA", "#93A0B8"
BLUE, GREEN, AMBER, RED = "#5AA9FF", "#4FD39A", "#FFC45C", "#FF7D7D"
FILL = {BLUE: "#1E3B5E", GREEN: "#1B4A3A", AMBER: "#54421E", RED: "#54282D", None: CARD}

FONTS = {
    False: ["/System/Library/Fonts/SFNS.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "C:/Windows/Fonts/segoeui.ttf"],
    True: ["/System/Library/Fonts/SFNS.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "C:/Windows/Fonts/segoeuib.ttf"],
}
_fonts = {}


def font(size, bold=False):
    if (size, bold) not in _fonts:
        path = next((p for p in FONTS[bold] if Path(p).exists()), None)
        f = ImageFont.truetype(path, size) if path else ImageFont.load_default(size)
        if path and "SFNS" in path:
            f.set_variation_by_name("Bold" if bold else "Medium")
        _fonts[size, bold] = f
    return _fonts[size, bold]


class Pen:
    """Draws in final pixels on a larger canvas, so the result is smooth."""

    def __init__(self, w=W, h=H, scale=S):
        self.w, self.h, self.s = w, h, scale
        self.img = Image.new("RGB", (w * scale, h * scale), BG)
        self.d = ImageDraw.Draw(self.img)

    def k(self, *v):
        return [x * self.s for x in v]

    def text(self, x, y, t, color=INK, size=18, bold=False, anchor="mm"):
        self.d.text(self.k(x, y), str(t), color, font(size * self.s, bold), anchor=anchor)

    def width(self, t, size=18, bold=False):
        return font(size * self.s, bold).getlength(t) / self.s

    def box(self, x, y, w, h, color=None, t=None, size=20, r=9, ink=None):
        self.d.rounded_rectangle(self.k(x, y, x + w, y + h), r * self.s, FILL.get(color, CARD), color or LINE, 2 * self.s)
        if t is not None:
            self.text(x + w / 2, y + h / 2, t, ink or INK, size, True)

    def line(self, a, b, color=LINE, width=3):
        self.d.line(self.k(*a, *b), color, width * self.s)

    def arrow(self, a, b, color=LINE, width=3):
        self.line(a, b, color, width)
        dx, dy = b[0] - a[0], b[1] - a[1]
        n = max((dx * dx + dy * dy) ** 0.5, 1)
        ux, uy = dx / n, dy / n
        tip = [(b[0] + ux, b[1] + uy), (b[0] - 10 * ux - 6 * uy, b[1] - 10 * uy + 6 * ux), (b[0] - 10 * ux + 6 * uy, b[1] - 10 * uy - 6 * ux)]
        self.d.polygon([v * self.s for p in tip for v in p], color)

    def dot(self, x, y, r, color=None, t=None, size=18, ink=None):
        self.d.ellipse(self.k(x - r, y - r, x + r, y + r), FILL.get(color, CARD), color or LINE, 2 * self.s)
        if t is not None:
            self.text(x, y, t, ink or INK, size, True)

    def pointer(self, x, y, label, color):
        """A small triangle pointing up at y, with a label below."""
        self.d.polygon(self.k(x, y, x - 8, y + 12, x + 8, y + 12), color)
        self.text(x, y + 25, label, color, 15, True)

    def done(self):
        return self.img.resize((self.w, self.h), Image.LANCZOS)


def cells(p, vals, y, color=lambda i: None, size=54, gap=8, ink=lambda i: INK, font_size=20):
    """A centred row of boxes. Returns the centre of box i, also for fractions."""
    n = len(vals)
    x0 = (W - n * size - (n - 1) * gap) / 2
    for i, v in enumerate(vals):
        p.box(x0 + i * (size + gap), y, size, size, color(i), v, font_size, ink=ink(i))
    return lambda i: x0 + i * (size + gap) + size / 2


def film(name, title, sub, states, draw, hold=1150, last=2600):
    """states: list of (caption, values, moving numbers). Moving numbers slide."""
    frames, times = [], []

    def shot(caption, v, m, ms):
        p = Pen()
        p.text(28, 30, title, INK, 21, True, "lm")
        p.text(W - 28, 30, sub, DIM, 15, False, "rm")
        draw(p, v, m)
        p.text(W / 2, H - 28, caption, INK, 17)
        if p.width(caption, 17) > W - 40:
            sys.exit(f"{name}: caption too long: {caption}")
        frames.append(p.done())
        times.append(ms)

    before = None
    for i, (caption, v, m) in enumerate(states):
        if before and any(before.get(k) != m[k] for k in m if k in before):
            for t in (0.15, 0.5, 0.85):
                t = t * t * (3 - 2 * t)
                shot(caption, v, {k: before.get(k, x) + (x - before.get(k, x)) * t for k, x in m.items()}, 50)
        shot(caption, v, m, last if i == len(states) - 1 else hold)
        before = m
    save(name, frames, times)


def save(name, frames, times):
    w, h = frames[0].size
    step = max(1, len(frames) // 8)
    sample = frames[::step] + [frames[-1]]
    sheet = Image.new("RGB", (w, h * len(sample)))
    for i, f in enumerate(sample):
        sheet.paste(f, (0, h * i))
    # Keep the main colours exact, and let Pillow pick the shades in between.
    exact = [BG, CARD, LINE, INK, DIM, *FILL.values(), *(c for c in FILL if c)]
    rgb = [v for c in dict.fromkeys(exact) for v in ImageColor.getrgb(c)]
    shades = sheet.quantize(160, method=Image.MEDIANCUT).getpalette()[:480]
    pal = Image.new("P", (1, 1))
    pal.putpalette((rgb + shades)[:768])
    small = [f.quantize(palette=pal, dither=Image.Dither.NONE) for f in frames]
    small[0].save(OUT / f"{name}.gif", save_all=True, append_images=small[1:], duration=times, loop=0, optimize=False)
    print(f"{name:<22}{len(frames):>4} frames {(OUT / f'{name}.gif').stat().st_size // 1024:>5} KB {sum(times) / 1000:>6.1f} s")


# ------------------------------------------------------------------ patterns

def two_pointers():
    a, goal, st = [2, 5, 8, 11, 14, 19, 23], 27, []
    i, j = 0, len(a) - 1
    while True:
        s = a[i] + a[j]
        v = (i, j, s == goal)
        if s == goal:
            st.append((f"{a[i]} + {a[j]} = {s}. Found it.", v, {"i": i, "j": j}))
            break
        big = s > goal
        st.append((f"{a[i]} + {a[j]} = {s}, too {'big. Drop the right one' if big else 'small. Drop the left one'}.", v, {"i": i, "j": j}))
        i, j = (i, j - 1) if big else (i + 1, j)

    def draw(p, v, m):
        lo, hi, ok = v
        c = cells(p, a, 120, lambda x: GREEN if ok and x in (lo, hi) else BLUE if x in (lo, hi) else None, ink=lambda x: INK if lo <= x <= hi else "#56617A")
        p.pointer(c(m["i"]), 184, "left", GREEN if ok else BLUE)
        p.pointer(c(m["j"]), 184, "right", GREEN if ok else BLUE)

    film("two-pointers", "Two pointers", f"sorted, find two that make {goal}", st, draw)


def sliding_window():
    s, st = "tomatoes", []
    left, best = 0, ""
    for r, ch in enumerate(s):
        if ch in s[left:r]:
            st.append((f"\"{ch}\" is already inside. Let go on the left.", (left, r, best, True), {"l": left, "r": r}))
            left = s.index(ch, left) + 1
        if r - left + 1 > len(best):
            best = s[left:r + 1]
            st.append((f"\"{s[left:r + 1]}\" has no repeats. New best: {len(best)}.", (left, r, best, False), {"l": left, "r": r}))
        else:
            st.append((f"\"{s[left:r + 1]}\" is fine again, but not longer.", (left, r, best, False), {"l": left, "r": r}))

    def draw(p, v, m):
        l, r, b, bad = v
        col = RED if bad else GREEN
        x0 = (W - len(s) * 54 - (len(s) - 1) * 8) / 2
        a, z = x0 + m["l"] * 62 - 8, x0 + m["r"] * 62 + 62
        p.d.rounded_rectangle(p.k(a, 112, z, 182), 14 * S, FILL[col], col, 3 * S)
        cells(p, s, 120, lambda i: col if bad and i in (r, s.index(s[r], l)) else None, ink=lambda i: INK if l <= i <= r else DIM)
        p.text(W / 2, 226, f"best so far: {b}  ({len(b)})", GREEN, 18, True)

    film("sliding-window", "Sliding window", "longest stretch with no repeats", st, draw)


def prefix_sums():
    a, k = [3, 4, -2, 5, -3, 7], 7
    pre = [0]
    for x in a:
        pre.append(pre[-1] + x)
    st, count = [("Start with a total of 0, before any number.", (0, [], 0), {"i": 0})], 0
    for i in range(1, len(pre)):
        hits = [j for j in range(i) if pre[j] == pre[i] - k]
        count += len(hits)
        t = f"Total {pre[i]}. Was there a total of {pre[i]} - {k} = {pre[i] - k} before? "
        t += "No." if not hits else "Yes, once." if len(hits) == 1 else f"Yes, {len(hits)} times."
        st.append((t, (i, hits, count), {"i": i}))

    def draw(p, v, m):
        i, hits, n = v
        first = min(hits, default=None)
        c = cells(p, a, 82, lambda x: GREEN if first is not None and first <= x < i else BLUE if x == i - 1 else None, ink=lambda x: INK if x < i else DIM)
        for j in range(len(pre)):
            x = c(j) - 31
            on = j <= i
            p.box(x - 23, 178, 46, 40, GREEN if j in hits else BLUE if j == i else None, pre[j] if on else "", 17)
        p.text(52, 109, "numbers", DIM, 14)
        p.text(52, 198, "totals", DIM, 14)
        p.text(W / 2, 256, f"stretches that add up to {k}: {n}", GREEN, 18, True)

    film("prefix-sums", "Prefix sums", f"count stretches with sum {k}", st, draw, 1500)


def hash_map():
    a, goal, st, seen = [9, 12, 7, 15, 6, 4], 13, [], {}
    for i, x in enumerate(a):
        ok = goal - x in seen
        st.append((f"{x} needs {goal} - {x} = {goal - x}. " + (f"Seen it, at position {seen[goal - x]}." if ok else "Not seen yet, so remember it."),
                   (i, dict(seen), seen.get(goal - x)), {"i": i}))
        if ok:
            break
        seen[x] = i

    def draw(p, v, m):
        i, mem, hit = v
        c = cells(p, a, 78, lambda x: GREEN if hit is not None and x in (i, hit) else BLUE if x == i else None, ink=lambda x: INK if x <= i else DIM)
        p.pointer(c(m["i"]), 139, "now", GREEN if hit is not None else BLUE)
        p.text(60, 230, "seen", DIM, 15)
        for n, (x, at) in enumerate(mem.items()):
            p.box(104 + n * 118, 208, 106, 44, GREEN if at == hit else None, f"{x}  at {at}", 16)

    film("hash-map", "Hash map", f"unsorted, find two that make {goal}", st, draw, 1500)


def binary_search():
    ok_from, st = 11, []
    lo, hi = 1, 16
    known = {}
    while lo < hi:
        mid = (lo + hi) // 2
        yes = mid >= ok_from
        st.append((f"Try {mid}. " + ("It works, so the answer is here or lower." if yes else "Too slow, so the answer is higher."), (lo, hi, mid, yes), {"m": mid - 1}))
        lo, hi = (lo, mid) if yes else (mid + 1, hi)
    st.append((f"One value left. {lo} is the smallest speed that works.", (lo, hi, lo, True), {"m": lo - 1}))

    def draw(p, v, m):
        lo, hi, mid, yes = v
        n = 16
        c = cells(p, range(1, n + 1), 124, lambda i: (GREEN if yes else RED) if i + 1 == mid else BLUE if lo <= i + 1 <= hi else None, 38, 5,
                  lambda i: INK if lo <= i + 1 <= hi else "#4C576E", 15)
        p.pointer(c(m["m"]), 170, "yes" if yes else "no", GREEN if yes else RED)
        p.text(W / 2, 92, f"still possible: {hi - lo + 1}", DIM, 16)

    film("binary-search", "Binary search on the answer", "smallest speed that is fast enough", st, draw, 1700)


def monotonic_stack():
    a = [6, 3, 1, 4, 2, 8]
    ans, stack, st = [None] * len(a), [], []
    for i, x in enumerate(a):
        while stack and a[stack[-1]] < x:
            j = stack.pop()
            ans[j] = x
            st.append((f"{x} is bigger than {a[j]}, so {a[j]} has its answer.", (i, stack[:], ans[:], j), {}))
        stack.append(i)
        st.append((f"{x} waits on the stack.", (i, stack[:], ans[:], None), {}))
    st.append((f"Nothing bigger came after {a[stack[0]]}, so it has no answer.", (len(a), stack[:], ["-" if v is None else v for v in ans], None), {}))

    def draw(p, v, m):
        i, stk, an, hit = v
        for k, x in enumerate(a):
            cx, h = 62 + k * 68, x * 15
            col = GREEN if k == hit else BLUE if k == i else AMBER if k in stk else None
            p.box(cx - 24, 206 - h, 48, h, col, None, r=6)
            p.text(cx, 206 - h - 13, x, INK if k <= i else DIM, 16, True)
            p.box(cx - 24, 222, 48, 36, GREEN if an[k] not in (None, "-") else None, an[k] if an[k] is not None else "", 16)
        p.text(500, 240, "next bigger", DIM, 14, anchor="lm")
        p.text(630, 70, "waiting", AMBER, 15, True)
        for k, j in enumerate(stk):
            p.box(595, 174 - k * 38, 70, 32, AMBER, a[j], 16, 6)

    film("monotonic-stack", "Monotonic stack", "next bigger number", st, draw, 1200)


def heap():
    a, k = [7, 3, 12, 5, 15, 9, 10], 3
    h, st = [], []
    for i, x in enumerate(a):
        if len(h) < k:
            heapq.heappush(h, x)
            t = f"Room for {k}, so keep {x}."
        elif x > h[0]:
            t = f"{x} beats {h[0]}, the weakest one kept. Swap them."
            heapq.heapreplace(h, x)
        else:
            t = f"{x} does not beat {h[0]}. Skip it."
        st.append((t, (i, h[:], x), {"i": i}))
    st.append((f"The {k} largest, and the top is the 3rd largest: {h[0]}.", (len(a) - 1, h[:], None), {"i": len(a) - 1}))

    def draw(p, v, m):
        i, hp, x = v
        c = cells(p, a, 66, lambda n: BLUE if n == i and x is not None else None, 48, 8, lambda n: INK if n <= i else DIM, 18)
        if x is not None:
            p.pointer(c(m["i"]), 119, "new", BLUE)
        pos = [(W / 2, 188), (W / 2 - 70, 254), (W / 2 + 70, 254)]
        for n in range(1, len(hp)):
            p.line(pos[0], pos[n])
        for n, val in enumerate(hp):
            p.dot(*pos[n], 24, AMBER if n == 0 else GREEN, val)
        p.text(W / 2 + 40, 188, "weakest one kept", AMBER, 14, anchor="lm")

    film("heap", "Heap", f"keep the {k} largest", st, draw, 1300)


def fast_slow_pointers():
    import math
    tail = [(70 + i * 82, 170) for i in range(3)]
    ring = [(430 + 105 * math.cos(math.pi + i * math.pi / 3), 170 + 82 * math.sin(math.pi + i * math.pi / 3)) for i in range(6)]
    pos = tail + ring
    nxt = lambda i: i + 1 if i < 8 else 3
    s = f = 0
    st = [("Both start at the head.", (s, f), {"sx": pos[0][0], "sy": pos[0][1], "fx": pos[0][0], "fy": pos[0][1]})]
    while True:
        s, f = nxt(s), nxt(nxt(f))
        t = "They meet, so there is a loop." if s == f else "Slow takes one step. Fast takes two."
        st.append((t, (s, f), {"sx": pos[s][0], "sy": pos[s][1], "fx": pos[f][0], "fy": pos[f][1]}))
        if s == f:
            break

    def draw(p, v, m):
        for i, a in enumerate(pos):
            b = pos[nxt(i)]
            n = math.dist(a, b)
            u = ((b[0] - a[0]) / n, (b[1] - a[1]) / n)
            p.arrow((a[0] + 25 * u[0], a[1] + 25 * u[1]), (b[0] - 27 * u[0], b[1] - 27 * u[1]))
        for i, a in enumerate(pos):
            p.dot(*a, 22, None, i + 1, 16)
        met = v[0] == v[1] and v[0]
        for key, col, r, w in (("f", AMBER, 30, 4), ("s", BLUE, 24, 4)):
            x, y = m[key + "x"], m[key + "y"]
            p.d.ellipse(p.k(x - r, y - r, x + r, y + r), None, GREEN if met else col, w * S)
        p.text(640, 150, "slow", BLUE, 17, True)
        p.text(640, 180, "fast", AMBER, 17, True)

    film("fast-slow-pointers", "Fast and slow pointers", "does the list loop?", st, draw, 1100)


def intervals():
    iv = [(1, 5), (3, 7), (4, 6), (9, 12), (11, 15), (17, 19)]
    out, st = [], []
    for n, (a, b) in enumerate(iv):
        if out and a <= out[-1][1]:
            old = out[-1][1]
            out[-1] = (out[-1][0], max(old, b))
            t = f"Starts at {a}, before {old}. Overlap, so the end is {out[-1][1]}."
        else:
            t = f"Starts at {a}, after {out[-1][1]}. Begin a new one." if out else "Sorted by start. Keep the first one."
            out.append((a, b))
        st.append((t, (n, out[:]), {}))
    st.append((f"{len(iv)} bookings become {len(out)} busy periods.", (len(iv), out[:]), {}))

    def draw(p, v, m):
        n, res = v
        X = lambda t: 90 + t * 31
        for k, (a, b) in enumerate(iv):
            y = 62 + k * 22
            p.box(X(a), y, X(b) - X(a), 17, BLUE if k == n else None, r=5)
        for t in range(0, 21, 2):
            p.line((X(t), 203), (X(t), 208), LINE, 2)
            p.text(X(t), 219, t, DIM, 12)
        p.line((X(0), 203), (X(20), 203), LINE, 2)
        for a, b in res:
            p.box(X(a), 236, X(b) - X(a), 34, GREEN, f"{a} to {b}", 15, 7)
        p.text(48, 253, "merged", DIM, 14)

    film("intervals", "Intervals", "merge the overlaps", st, draw, 1500)


TREE_POS = {1: (380, 80), 2: (230, 145), 3: (530, 145), 4: (150, 210), 5: (310, 210), 6: (600, 210), 7: (260, 270)}
TREE = {1: (2, 3), 2: (4, 5), 3: (None, 6), 4: (None, None), 5: (7, None), 6: (None, None), 7: (None, None)}


def tree_recursion():
    st, depth = [], {}

    def go(n):
        if n is None:
            return 0
        kids = [go(c) for c in TREE[n]]
        depth[n] = 1 + max(kids)
        t = "Nothing below, so the depth is 1." if not any(kids) else f"The children say {kids[0]} and {kids[1]}. Take the larger and add 1: {depth[n]}."
        st.append((t, (n, dict(depth)), {}))
        return depth[n]

    go(1)
    st.append((f"The root answers for the whole tree: {depth[1]}.", (1, dict(depth)), {}))

    def draw(p, v, m):
        now, known = v
        for n, kids in TREE.items():
            for c in kids:
                if c:
                    p.line(TREE_POS[n], TREE_POS[c], GREEN if c in known else LINE)
        for n, (x, y) in TREE_POS.items():
            p.dot(x, y, 23, BLUE if n == now else GREEN if n in known else None, known.get(n, "?"), 18, INK if n in known else DIM)

    film("tree-recursion", "Tree recursion", "how deep is the tree?", st, draw, 1500)


def graph_search():
    g = ["......#..", ".##.#.#..", ".#..#....", "...##.##.", ".#.....#."]
    R, C, end = 5, 9, (4, 8)
    dist, q, came = {(0, 0): 0}, deque([(0, 0)]), {}
    while q:
        r, c = q.popleft()
        for y, x in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= y < R and 0 <= x < C and g[y][x] == "." and (y, x) not in dist:
                dist[y, x], came[y, x] = dist[r, c] + 1, (r, c)
                q.append((y, x))
    total = dist[end]
    path, at = {end}, end
    while at in came:
        at = came[at]
        path.add(at)
    st = [("Everything one step away, then two, then three.", (d, False), {}) for d in range(total)]
    st.append((f"The first time it reaches the exit is the shortest: {total} steps.", (total, True), {}))

    def draw(p, v, m):
        d, end_shown = v
        z = 42
        x0 = (W - C * z) / 2
        for r in range(R):
            for c in range(C):
                x, y, k = x0 + c * z, 66 + r * z, dist.get((r, c), 99)
                if g[r][c] == "#":
                    p.d.rounded_rectangle(p.k(x + 2, y + 2, x + z - 2, y + z - 2), 6 * S, "#4A566F")
                    continue
                col = GREEN if end_shown and (r, c) in path else None if k > d else AMBER if k == d and not end_shown else BLUE
                p.box(x + 2, y + 2, z - 4, z - 4, col, k if k <= d else "exit" if (r, c) == end else "", 14 if k <= d else 12, 6, DIM if k > d else INK)

    film("graph-search", "Breadth-first search", "fewest steps through a grid", st, draw, 420)


NET = {"A": (110, 165), "B": (260, 95), "C": (260, 240), "D": (440, 95), "E": (440, 240), "F": (600, 165)}
ROADS = [("A", "B", 7), ("A", "C", 2), ("C", "B", 3), ("B", "D", 4), ("C", "E", 8), ("D", "E", 1), ("D", "F", 6), ("E", "F", 3)]


def network(p, line_color, dot_color, label, weights=True):
    for a, b, w in ROADS:
        p.line(NET[a], NET[b], line_color(a, b))
        if weights:
            x, y = (NET[a][0] + NET[b][0]) / 2, (NET[a][1] + NET[b][1]) / 2
            p.d.ellipse(p.k(x - 13, y - 13, x + 13, y + 13), BG)
            p.text(x, y, w, INK, 16, True)
    for n, (x, y) in NET.items():
        p.dot(x, y, 25, dot_color(n), n, 19)
        if label(n) is not None:
            p.text(x, y - 38 if y < 200 else y + 38, label(n), INK, 16, True)


def dijkstra():
    best, done, st = {"A": 0}, [], []
    while len(done) < 6:
        n = min((x for x in best if x not in done), key=best.get)
        done.append(n)
        better = []
        for a, b, w in ROADS:
            for x, y in ((a, b), (b, a)):
                if x == n and best[n] + w < best.get(y, 999):
                    better.append(f"{y} now costs {best[n] + w}")
                    best[y] = best[n] + w
        t = f"{n} is the cheapest open place, so its cost of {best[n]} is final."
        st.append((t, (n, done[:], {k: v for k, v in best.items()}), {}))
    st.append((f"Every cost is final. The cheapest way to F costs {best['F']}.", (None, done[:], dict(best)), {}))

    def draw(p, v, m):
        now, fin, cost = v
        network(p, lambda a, b: BLUE if now in (a, b) else LINE, lambda n: BLUE if n == now else GREEN if n in fin else AMBER if n in cost else None, lambda n: cost.get(n, "?"))
        for i, (t, c) in enumerate((("open", AMBER), ("now", BLUE), ("final", GREEN))):
            p.text(705, 135 + i * 28, t, c, 15, True)

    film("dijkstra", "Dijkstra's algorithm", "cheapest way from A", st, draw, 1900)


def union_find():
    pos = {1: (120, 105), 2: (265, 105), 3: (120, 225), 4: (265, 225), 5: (430, 105), 6: (575, 105), 7: (500, 225)}
    pairs = [(1, 2), (3, 4), (5, 6), (2, 4), (6, 7), (1, 3)]
    col, lead, links = [BLUE, AMBER, GREEN, RED, "#C79BFF", "#5FD6E8", "#FF9FD0"], {i: i for i in pos}, []
    st = [("Seven items, and each is its own group.", (dict(lead), [], None), {})]
    for a, b in pairs:
        x, y = lead[a], lead[b]
        if x == y:
            st.append((f"{a} and {b} already have the same leader. This link closes a loop.", (dict(lead), links[:], (a, b)), {}))
            continue
        lead = {k: x if v == y else v for k, v in lead.items()}
        links.append((a, b))
        st.append((f"Link {a} and {b}. Their groups become one.", (dict(lead), links[:], None), {}))

    def draw(p, v, m):
        ld, ln, bad = v
        for a, b in ln:
            p.line(pos[a], pos[b], col[ld[a] - 1], 4)
        if bad:
            p.line(pos[bad[0]], pos[bad[1]], RED, 4)
        for n, (x, y) in pos.items():
            FILL.setdefault(col[ld[n] - 1], "#2C3148")
            p.dot(x, y, 25, col[ld[n] - 1], n, 19)
        p.text(690, 150, len(set(ld.values())), INK, 40, True)
        p.text(690, 185, "groups", DIM, 15)

    film("union-find", "Union-find", "which items are connected?", st, draw, 1500)


def backtracking():
    a, goal, st, found = [2, 3, 5], 5, [], []
    pos = {(): (380, 78)}
    for d in range(3):
        for path in [k for k in pos if len(k) == d]:
            for take in (1, 0):
                x, y = pos[path]
                pos[path + (take,)] = (x + (-1 if take else 1) * (168, 84, 42)[d], y + 58)
    pick = lambda p: [v for v, t in zip(a, p) if t]
    seen = set()

    def go(p):
        seen.add(p)
        s, name = sum(pick(p)), " + ".join(map(str, pick(p))) or "nothing"
        if s == goal:
            found.append(p)
            st.append((f"{name} = {goal}. Save it, then go back.", (p, set(seen), found[:], None), {}))
        elif s > goal or len(p) == len(a):
            st.append((f"{name} makes {s}. " + ("Too much" if s > goal else "Not enough") + ", so undo and go back.", (p, set(seen), found[:], p), {}))
        else:
            st.append((f"Holding {name}. Take the {a[len(p)]}, or leave it?", (p, set(seen), found[:], None), {}))
            go(p + (1,))
            go(p + (0,))

    go(())
    st.append((f"Two groups make {goal}: 2 + 3, and 5.", ((), set(seen), found[:], None), {}))

    def draw(p, v, m):
        now, vis, ok, dead = v
        for k, xy in pos.items():
            if k:
                on = now[:len(k)] == k
                p.line(pos[k[:-1]], xy, (RED if dead else GREEN if now in ok else BLUE) if on else LINE, 4 if on else 2)
        for k, (x, y) in pos.items():
            c = GREEN if k in ok else (RED if dead else BLUE) if k == now else None
            txt = sum(pick(k)) if k in vis else ""
            p.dot(x, y, 18, c, txt, 15, INK if k in vis else DIM)
        for d in range(3):
            p.text(60, 107 + d * 58, f"take {a[d]}?", DIM, 14)

    film("backtracking", "Backtracking", f"every group of 2, 3, 5 that makes {goal}", st, draw, 1250)


def dynamic_programming():
    coins, goal = [1, 4, 5], 8
    best, st = [0], [("0 needs no coins.", (0, [0], None), {})]
    for n in range(1, goal + 1):
        opts = {c: best[n - c] + 1 for c in coins if c <= n}
        best.append(min(opts.values()))
        c = min(opts, key=lambda x: (opts[x], -x))
        t = f"{n}: last coin {c}, plus the {best[n - c]} for {n - c}. That makes {best[n]}."
        st.append((t, (n, best[:], c), {}))
    st.append(("8 is 4 + 4. Taking the 5 first would have needed four coins.", (goal, best[:], 4), {}))

    def draw(p, v, m):
        n, b, coin = v
        c = cells(p, [b[i] if i < len(b) else "" for i in range(goal + 1)], 170, lambda i: GREEN if i == n else BLUE if coin and any(i == n - k for k in coins) else None, 56, 8)
        for i in range(goal + 1):
            p.text(c(i), 244, i, INK if i == n else DIM, 15, i == n)
        p.text(W / 2, 266, "amount", DIM, 13)
        for level, k in enumerate(coins):
            if coin and k <= n:
                pick = k == coin
                x1, x2, top = c(n - k), c(n), 142 - level * 26
                col = GREEN if pick else LINE
                p.d.line(p.k(x1, 166, x1, top, x2, top, x2, 166), col, (4 if pick else 2) * S, joint="curve")
                p.text((x1 + x2) / 2, top - 11, f"+{k}", col if pick else DIM, 14, True)

    film("dynamic-programming", "Dynamic programming", "fewest coins, using 1, 4 and 5", st, draw, 1500)


# ------------------------------------------------------------ the two others

def hero():
    items = [
        (["Find the ", "*longest stretch", " of songs", "\nwith ", "*no artist repeated", "."], "Sliding window", "a contiguous stretch, and a rule"),
        (["Find the ", "*smallest", " delivery van", "\nthat ", "*still finishes in 5 days", "."], "Binary search", "no, no, no, yes, yes: find the first yes"),
        (["How many days until", "\nthe ", "*next warmer day", "?"], "Monotonic stack", "the next bigger item"),
        (["List ", "*every way", " to seat", "\n", "*8 guests", " around a table."], "Backtracking", "every arrangement, and tiny input"),
    ]
    frames, times = [], []
    for n, (parts, name, why) in enumerate(items):
        for stage in range(3):
            p = Pen()
            p.text(W / 2, 46, "Which pattern is it?", DIM, 17, True)
            lines = [[]]
            for t in parts:
                if t.startswith("\n"):
                    lines.append([])
                    t = t[1:]
                if t:
                    lines[-1].append(t)
            for i, ln in enumerate(lines):
                x = (W - sum(p.width(t.lstrip("*"), 29, True) for t in ln)) / 2
                for t in ln:
                    clue, t = t[0] == "*", t.lstrip("*")
                    w = p.width(t, 29, True)
                    if clue and stage:
                        p.d.rounded_rectangle(p.k(x - 4, 91 + i * 48, x + w + 4, 131 + i * 48), 7 * S, FILL[AMBER])
                    p.text(x, 111 + i * 48, t, AMBER if clue and stage else INK, 29, True, "lm")
                    x += w
            if stage == 2:
                w = p.width(name, 25, True) + 56
                p.box((W - w) / 2, 214, w, 54, GREEN, name, 25, 12)
                p.text(W / 2, 292, why, DIM, 17)
            for i in range(len(items)):
                p.dot(W / 2 - 27 + i * 18, 322, 3, BLUE if i == n else None)
            frames.append(p.done())
            times.append((1900, 1300, 2300)[stage])
    save("hero", frames, times)


def flowchart():
    groups = [
        ("An array or a string", BLUE, [
            ("A contiguous stretch, longest or shortest", "Sliding window"),
            ("Stretches with an exact sum, or many range sums", "Prefix sums"),
            ("A pair or triple, and it is sorted (or may be)", "Two pointers"),
            ("Seen before? Counting? Grouping?", "Hash map"),
            ("The next bigger or smaller item", "Monotonic stack"),
            ("Starts and ends that overlap", "Intervals")]),
        ("Many options", AMBER, [
            ("The k largest, or the best one so far", "Heap"),
            ("A spot in sorted data, or the least that works", "Binary search"),
            ("Best total or number of ways, over many choices", "Dynamic programming"),
            ("Every combination, and n is tiny", "Backtracking")]),
        ("A linked list or a tree", GREEN, [
            ("A loop, the middle, or n-th from the end", "Fast and slow pointers"),
            ("Depth, path, check or ancestor", "Tree recursion")]),
        ("A grid or a network", "#C79BFF", [
            ("Fewest equal steps, areas, or an order", "Graph search"),
            ("Cheapest route, and steps cost different amounts", "Dijkstra"),
            ("Groups that merge over time", "Union-find")]),
    ]
    FILL["#C79BFF"] = "#3A2F55"
    w, row, gap = 1200, 48, 26
    h = 120 + sum(len(g[2]) * row + gap for g in groups) + 30
    p = Pen(w, h)
    p.text(48, 46, "Which pattern is it?", INK, 32, True, "lm")
    for x, t in ((48, "WHAT ARE YOU GIVEN?"), (400, "WHAT DOES IT ASK FOR?"), (906, "TRY")):
        p.text(x, 94, t, DIM, 14, True, "lm")
    y = 118
    for name, col, rows in groups:
        mid = y + len(rows) * row / 2
        p.box(48, mid - 32, 256, 64, col, name, 20, 12)
        for i, (ask, ans) in enumerate(rows):
            cy = y + i * row + row / 2
            p.d.line(p.k(304, mid, 346, mid, 346, cy, 384, cy), LINE, 2 * S, joint="curve")
            p.box(384, cy - 19, 452, 38, None, None, r=8)
            p.text(400, cy, ask, INK, 17, False, "lm")
            assert p.width(ask, 17) < 424, ask
            p.arrow((836, cy), (892, cy), col, 2)
            p.box(904, cy - 19, 248, 38, col, ans, 17, 8)
        y += len(rows) * row + gap
    p.text(48, h - 26, "Check the input size too: it tells you how slow you may be.", DIM, 15, False, "lm")
    p.img.quantize(128, dither=Image.Dither.NONE).save(OUT / "flowchart.png", optimize=True)
    print("flowchart", p.img.size, (OUT / "flowchart.png").stat().st_size // 1024, "KB")


ALL = {f.__name__.replace("_", "-"): f for f in (
    two_pointers, sliding_window, prefix_sums, hash_map, binary_search, monotonic_stack, heap, fast_slow_pointers, intervals,
    tree_recursion, graph_search, dijkstra, union_find, backtracking, dynamic_programming, hero, flowchart)}

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for wanted in sys.argv[1:] or ALL:
        if wanted not in ALL:
            sys.exit(f"Unknown picture {wanted}. Choose from: {', '.join(ALL)}")
        ALL[wanted]()
