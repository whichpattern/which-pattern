"""Runs the code blocks in patterns/*.md, exactly as they appear on the pages.

Python is compared with slow, obviously correct solutions on random input.
JavaScript, Java and C++ must then give the same answers.

    python3 tests/run.py                    all languages found on this machine
    python3 tests/run.py python javascript  only these

Needs nothing beyond Python. The other languages need node, a JDK or g++.
"""
import itertools
import json
import random
import re
import shutil
import subprocess
import sys
import tempfile
from collections import deque
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ROUNDS = 150
R = random.randint
random.seed(7)

# ---------------------------------------------------------------- templates

LANGS = {"python": "python", "javascript": "javascript", "java": "java", "cpp": "cpp"}


def load():
    found = {}
    for page in sorted((ROOT / "patterns").glob("*.md")):
        parts = re.split(r"<!-- template: ([\w-]+) -->", page.read_text())
        for name, body in zip(parts[1::2], parts[2::2]):
            found[name] = {lang: re.search(rf"```{lang}\n(.*?)\n```", body, re.S).group(1) for lang in LANGS}
    return found


CODE = load()

# Name of the function per template: Python, then the other languages.
NAMES = {
    "two-pointers": ("pair_with_sum", "pairWithSum"),
    "window-longest": ("longest_window", "longestWindow"),
    "window-shortest": ("shortest_window", "shortestWindow"),
    "prefix-range": ("range_sums", "rangeSums"),
    "prefix-count": ("count_with_sum", "countWithSum"),
    "hash-map": ("two_sum", "twoSum"),
    "search-boundary": ("first_at_least", "firstAtLeast"),
    "search-answer": ("min_capacity", "minCapacity"),
    "mono-stack": ("next_greater", "nextGreater"),
    "heap-top-k": ("kth_largest", "kthLargest"),
    "fast-slow": ("has_cycle", "hasCycle"),
    "intervals": ("merge", "merge"),
    "tree-depth": ("max_depth", "maxDepth"),
    "tree-levels": ("level_sums", "levelSums"),
    "graph-bfs": ("shortest_path", "shortestPath"),
    "graph-topo": ("build_order", "buildOrder"),
    "dijkstra": ("cheapest", "cheapest"),
    "union-find": ("count_groups", "countGroups"),
    "backtracking": ("picks_with_sum", "picksWithSum"),
    "dp-one": ("fewest_coins", "fewestCoins"),
    "dp-two": ("common_length", "commonLength"),
}
missing = set(NAMES) ^ set(CODE)
if missing:
    sys.exit(f"Templates and tests do not match: {sorted(missing)}")

PY = {}
for name in CODE:
    exec(CODE[name]["python"], PY)


class Node:
    def __init__(self, val):
        self.val, self.left, self.right, self.next = val, None, None, None


def tree(a, i=0):
    """Builds a tree from a list where 0 means no node."""
    if i >= len(a) or not a[i]:
        return None
    node = Node(a[i])
    node.left, node.right = tree(a, 2 * i + 1), tree(a, 2 * i + 2)
    return node


def linked(n, back_to):
    """n nodes in a row. The last one points to node back_to, or nowhere if -1."""
    nodes = [Node(i) for i in range(n)]
    for a, b in zip(nodes, nodes[1:]):
        a.next = b
    if n and back_to >= 0:
        nodes[-1].next = nodes[back_to]
    return nodes[0] if n else None


# ------------------------------------------------- slow, simple solutions

def spans(n):
    return [(i, j) for i in range(n) for j in range(i, n)]


def grid_steps(g):
    rows, cols = len(g), len(g[0])
    dist = [[10**6] * cols for _ in range(rows)]
    dist[0][0] = 0 if not g[0][0] else 10**6
    for _ in range(rows * cols):
        for r, c in itertools.product(range(rows), range(cols)):
            for y, x in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= y < rows and 0 <= x < cols and not g[r][c] and not g[y][x]:
                    dist[r][c] = min(dist[r][c], dist[y][x] + 1)
    return dist[-1][-1] if dist[-1][-1] < 10**6 else -1


def merged(iv):
    # Doubling the numbers tells touching ranges (1-2, 2-3) from close ones (1-2, 3-4).
    points = sorted({p for a, b in iv for p in range(2 * a, 2 * b + 1)})
    out = []
    for p in points:
        if out and p == out[-1][1] + 1:
            out[-1][1] = p
        else:
            out.append([p, p])
    return [[a // 2, b // 2] for a, b in out]


def valid_order(order, n, needs):
    if not order:
        return not any(
            all(p.index(first) < p.index(task) for task, first in needs)
            for p in itertools.permutations(range(n))
        )
    return sorted(order) == list(range(n)) and all(order.index(f) < order.index(t) for t, f in needs)


def cases():
    """Yields template, arguments and the Python answer, once it is checked."""

    def check(name, args, ok, shown=None):
        got = PY[NAMES[name][0]](*(shown or args))
        if not (ok(got) if callable(ok) else got == ok):
            sys.exit(f"python {name}{args} gave {got}")
        return name, args, got

    for _ in range(ROUNDS):
        a = [R(-9, 9) for _ in range(R(1, 8))]
        pos = [R(1, 9) for _ in range(R(1, 8))]
        n = len(a)

        s = "".join(random.choice("abcde") for _ in range(R(0, 9)))
        yield check("window-longest", (s,), max([j - i + 1 for i, j in spans(len(s)) if len(set(s[i:j + 1])) == j - i + 1], default=0))
        t = R(1, 40)
        yield check("window-shortest", (t, pos), min([j - i + 1 for i, j in spans(len(pos)) if sum(pos[i:j + 1]) >= t], default=0))

        b, t = sorted(a), R(-10, 10)
        yield check("search-boundary", (b, t), sum(x < t for x in b))
        days = R(1, 8)

        def days_needed(cap):
            used, load = 1, 0
            for w in pos:
                if load + w > cap:
                    used, load = used + 1, 0
                load += w
            return used

        yield check("search-answer", (pos, days), next(c for c in itertools.count(max(pos)) if days_needed(c) <= days))

        g = [[int(random.random() < 0.3) for _ in range(4)] for _ in range(R(1, 4))]
        yield check("graph-bfs", (g,), grid_steps(g))
        m = R(2, 5)
        needs = [random.sample(range(m), 2) for _ in range(R(0, 5))]
        yield check("graph-topo", (m, needs), lambda got: valid_order(got, m, needs))

        k = R(-6, 6)
        yield check("prefix-count", (a, k), sum(sum(a[i:j + 1]) == k for i, j in spans(n)))
        q = [sorted((R(0, n - 1), R(0, n - 1))) for _ in range(3)]
        yield check("prefix-range", (a, q), [sum(a[x:y + 1]) for x, y in q])

        def pair_ok(nums, target):
            pairs = [[i, j] for i, j in itertools.combinations(range(len(nums)), 2) if nums[i] + nums[j] == target]
            return lambda got: got in pairs if pairs else got == []

        c = sorted(random.sample(range(-9, 15), R(1, 8)))
        yield check("two-pointers", (c, t), pair_ok(c, t))
        yield check("hash-map", (a, t), pair_ok(a, t))

        yield check("mono-stack", (a,), [next((y for y in a[i + 1:] if y > x), -1) for i, x in enumerate(a)])
        k = R(1, n)
        yield check("heap-top-k", (a, k), sorted(a)[-k])

        size, back = (v := R(0, 8)), R(-1, v - 1) if v else -1
        yield check("fast-slow", (size, back), back >= 0, (linked(size, back),))
        iv = [sorted((R(0, 20), R(0, 20))) for _ in range(R(1, 6))]
        yield check("intervals", (iv,), merged(iv))

        tr = [R(0, 5) for _ in range(R(0, 15))]
        levels, todo = {}, deque([(0, 0)])
        while todo:
            i, d = todo.popleft()
            if i < len(tr) and tr[i]:
                levels[d] = levels.get(d, 0) + tr[i]
                todo += [(2 * i + 1, d + 1), (2 * i + 2, d + 1)]
        yield check("tree-depth", (tr,), len(levels), (tree(tr),))
        yield check("tree-levels", (tr,), list(levels.values()), (tree(tr),))

        v = R(1, 6)
        roads = [[R(0, v - 1), R(0, v - 1), R(0, 9)] for _ in range(R(0, 10))]
        start = R(0, v - 1)
        cost = [10**6] * v
        cost[start] = 0
        for _ in range(v):
            for x, y, w in roads:
                cost[y] = min(cost[y], cost[x] + w)
        yield check("dijkstra", (v, roads, start), [x if x < 10**6 else -1 for x in cost])
        links = [[R(0, v - 1), R(0, v - 1)] for _ in range(R(0, 6))]
        label = list(range(v))
        for x, y in links:
            label = [label[x] if other == label[y] else other for other in label]
        yield check("union-find", (v, links), len(set(label)))

        z, t = [R(1, 6) for _ in range(R(1, 6))], R(1, 12)
        every = sorted(list(s) for r in range(len(z) + 1) for s in itertools.combinations(z, r) if sum(s) == t)
        yield check("backtracking", (z, t), lambda got: sorted(got) == every)
        coins, amount = random.sample(range(1, 8), R(1, 3)), R(0, 15)
        reach, used = {0}, 0
        while amount not in reach and used < 20:
            reach, used = reach | {x + y for x in reach for y in coins}, used + 1
        yield check("dp-one", (coins, amount), used if amount in reach else -1)
        s1, s2 = ("".join(random.choice("abc") for _ in range(R(0, 6))) for _ in "12")

        def subs(s):
            return {"".join(x) for r in range(len(s) + 1) for x in itertools.combinations(s, r)}

        yield check("dp-two", (s1, s2), max(map(len, subs(s1) & subs(s2))))


# ----------------------------------------------------------- other languages

NESTED = {("prefix-range", 1), ("dijkstra", 1), ("union-find", 1), ("intervals", 0), ("graph-bfs", 0), ("graph-topo", 1)}


def show(x):
    return ",".join(map(show, x)) if isinstance(x, (list, tuple)) else str(int(x))


def call(lang, name, args):
    def arg(i, x):
        text = json.dumps(x)
        if isinstance(x, (int, str)) or lang == "javascript":
            return text
        two = (name, i) in NESTED
        kind = {"java": "new int[][]" if two else "new int[]", "cpp": "vector<vector<int>>" if two else "vector<int>"}
        return kind[lang] + text.replace("[", "{").replace("]", "}")

    inside = ", ".join(arg(i, x) for i, x in enumerate(args))
    if name.startswith("tree"):
        inside = f"tree({inside}, 0)"
    if name == "fast-slow":
        inside = f"linked({inside})"
    func = NAMES[name][1]
    if lang == "cpp" and name == "intervals":
        func = "mergeIntervals"
    return f"show({func}({inside}));"


JS = """
const show = (x) => console.log(typeof x === 'boolean' ? Number(x) : String(x));
const tree = (a, i) => (i < a.length && a[i] ? { val: a[i], left: tree(a, 2 * i + 1), right: tree(a, 2 * i + 2) } : null);
function linked(n, back) {
  const a = Array.from({ length: n }, (_, i) => ({ val: i, next: null }));
  a.forEach((x, i) => { x.next = a[i + 1] ?? null; });
  if (n && back >= 0) a[n - 1].next = a[back];
  return a[0] ?? null;
}
"""

CPP_TOP = "".join(f"#include <{x}>\n" for x in "iostream vector queue array string unordered_map algorithm climits functional".split()) + """
using namespace std;
struct TreeNode { int val; TreeNode *left, *right; };
struct ListNode { int val; ListNode* next; };
"""
CPP = """
TreeNode* tree(vector<int> a, int i) { return i < (int)a.size() && a[i] ? new TreeNode{a[i], tree(a, 2 * i + 1), tree(a, 2 * i + 2)} : nullptr; }
ListNode* linked(int n, int back) {
    vector<ListNode*> a;
    for (int i = 0; i < n; i++) a.push_back(new ListNode{i, nullptr});
    for (int i = 0; i + 1 < n; i++) a[i]->next = a[i + 1];
    if (n && back >= 0) a[n - 1]->next = a[back];
    return n ? a[0] : nullptr;
}
string text(long long x) { return to_string(x); }
template <class T> string text(const vector<T>& v) { string o; for (size_t i = 0; i < v.size(); i++) o += (i ? "," : "") + text(v[i]); return o; }
template <class T> void show(const T& x) { cout << text(x) << "\\n"; }
"""

JAVA_TOP = """import java.util.*;
class TreeNode { int val; TreeNode left, right; }
class ListNode { int val; ListNode next; }
class Main {
"""
JAVA = """
TreeNode tree(int[] a, int i) {
    if (i >= a.length || a[i] == 0) return null;
    TreeNode t = new TreeNode();
    t.val = a[i]; t.left = tree(a, 2 * i + 1); t.right = tree(a, 2 * i + 2);
    return t;
}
ListNode linked(int n, int back) {
    ListNode[] a = new ListNode[n];
    for (int i = 0; i < n; i++) a[i] = new ListNode();
    for (int i = 0; i + 1 < n; i++) a[i].next = a[i + 1];
    if (n > 0 && back >= 0) a[n - 1].next = a[back];
    return n > 0 ? a[0] : null;
}
static void show(boolean b) { System.out.println(b ? 1 : 0); }
static void show(int b) { System.out.println(b); }
static void show(int[] b) { show((Object) Arrays.toString(b)); }
static void show(long[] b) { show((Object) Arrays.toString(b)); }
static void show(int[][] b) { show((Object) Arrays.deepToString(b)); }
static void show(Object o) { System.out.println(o.toString().replaceAll("[\\\\[\\\\] ]", "")); }
"""


def program(lang, tests):
    code = "\n".join(re.sub(r"^(import .*|#include .*)\n", "", CODE[n][lang], flags=re.M) for n in CODE)
    calls = [call(lang, name, args) for name, args, _ in tests]
    if lang == "javascript":
        return "\n".join([code, JS, *calls])
    # Small functions, because Java limits the size of one.
    parts = [calls[i:i + 200] for i in range(0, len(calls), 200)]
    body = "\n".join(f"void part{i}() {{ {' '.join(c)} }}" for i, c in enumerate(parts))
    run = " ".join(f"part{i}();" for i in range(len(parts)))
    if lang == "cpp":
        return f"{CPP_TOP}{code}{CPP}{body}\nint main() {{ {run} }}"
    run = run.replace("part", "m.part")
    return f"{JAVA_TOP}{code}{JAVA}{body}\npublic static void main(String[] x) {{ Main m = new Main(); {run} }}\n}}"


TOOLS = {
    "javascript": ("node", "main.js", ["node main.js"]),
    "java": ("javac", "Main.java", ["javac -nowarn Main.java", "java Main"]),
    "cpp": ("g++", "main.cpp", ["g++ -std=c++17 main.cpp -o main", "./main"]),
}


def main():
    wanted = sys.argv[1:] or list(LANGS)
    unknown = set(wanted) - set(LANGS)
    if unknown:
        sys.exit(f"Unknown language: {sorted(unknown)}. Choose from {list(LANGS)}.")
    tests = list(cases())
    print(f"python      {len(tests)} cases, all correct")
    failed = False
    for lang in wanted:
        if lang == "python":
            continue
        tool, filename, steps = TOOLS[lang]
        if not shutil.which(tool):
            print(f"{lang:<11} skipped, {tool} is not installed")
            failed |= bool(sys.argv[1:])
            continue
        with tempfile.TemporaryDirectory() as folder:
            Path(folder, filename).write_text(program(lang, tests))
            for step in steps:
                done = subprocess.run(step.split(), cwd=folder, capture_output=True, text=True)
                if done.returncode:
                    print(f"{lang:<11} failed\n{done.stderr[:2000]}")
                    failed = True
                    break
            else:
                lines = done.stdout.split("\n")[:-1]
                wrong = [(t, line) for t, line in zip(tests, lines) if show(t[2]) != line]
                if wrong or len(lines) != len(tests):
                    failed = True
                    print(f"{lang:<11} {len(wrong)} wrong, {len(lines)} of {len(tests)} answered. First: {wrong[:1]}")
                else:
                    print(f"{lang:<11} {len(tests)} cases, all correct")
    sys.exit(failed)


if __name__ == "__main__":
    main()
