# Graph search (BFS and DFS)

BFS explores in rings, so the first time it reaches a place is by the fewest steps.

![Graph search (BFS and DFS), step by step](../assets/graph-search.gif)

**Time** O(V + E) &nbsp;·&nbsp; **Memory** O(V)

## Clues in the problem

- A grid, a maze, a network, or states that lead to other states.
- Fewest moves, where every move costs the same.
- Counting connected areas, or finding an order that respects prerequisites.

**Input size.** A grid of up to about 1,000 by 1,000, or 100,000 nodes and edges.

## Why it works

A queue keeps places in the order they were found, so everything one step away is handled before anything two steps away. For connected areas, the order does not matter and DFS is just as good.

## Template

### Fewest steps through a grid

<!-- template: graph-bfs -->
<details open>
<summary><b>Python</b></summary>

```python
from collections import deque

def shortest_path(grid: list[list[int]]) -> int:
    rows, cols = len(grid), len(grid[0])
    if grid[0][0] == 1:
        return -1
    queue = deque([(0, 0, 0)])                # row, col, distance
    seen = {(0, 0)}
    while queue:
        r, c, dist = queue.popleft()
        if (r, c) == (rows - 1, cols - 1):
            return dist
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if (0 <= nr < rows and 0 <= nc < cols
                    and grid[nr][nc] == 0 and (nr, nc) not in seen):
                seen.add((nr, nc))            # mark when you add it, not when you pop it
                queue.append((nr, nc, dist + 1))
    return -1
```

</details>

<details>
<summary><b>JavaScript</b></summary>

```javascript
function shortestPath(grid) {
  const rows = grid.length, cols = grid[0].length;
  if (grid[0][0] === 1) return -1;
  const seen = grid.map((row) => row.map(() => false));
  const queue = [[0, 0, 0]];                // row, col, distance
  seen[0][0] = true;
  for (let i = 0; i < queue.length; i++) {  // an index is faster than shift()
    const [r, c, dist] = queue[i];
    if (r === rows - 1 && c === cols - 1) return dist;
    for (const [dr, dc] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
      const nr = r + dr, nc = c + dc;
      if (nr < 0 || nc < 0 || nr >= rows || nc >= cols) continue;
      if (grid[nr][nc] === 1 || seen[nr][nc]) continue;
      seen[nr][nc] = true;                  // mark when you add it, not when you pop it
      queue.push([nr, nc, dist + 1]);
    }
  }
  return -1;
}
```

</details>

<details>
<summary><b>Java</b></summary>

```java
int shortestPath(int[][] grid) {
    int rows = grid.length, cols = grid[0].length;
    if (grid[0][0] == 1) return -1;
    int[][] moves = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
    boolean[][] seen = new boolean[rows][cols];
    Queue<int[]> queue = new ArrayDeque<>();
    queue.add(new int[]{0, 0, 0});            // row, col, distance
    seen[0][0] = true;
    while (!queue.isEmpty()) {
        int[] cur = queue.poll();
        if (cur[0] == rows - 1 && cur[1] == cols - 1) return cur[2];
        for (int[] m : moves) {
            int nr = cur[0] + m[0], nc = cur[1] + m[1];
            if (nr < 0 || nc < 0 || nr >= rows || nc >= cols) continue;
            if (grid[nr][nc] == 1 || seen[nr][nc]) continue;
            seen[nr][nc] = true;              // mark when you add it, not when you pop it
            queue.add(new int[]{nr, nc, cur[2] + 1});
        }
    }
    return -1;
}
```

</details>

<details>
<summary><b>C++</b></summary>

```cpp
int shortestPath(const vector<vector<int>>& grid) {
    int rows = grid.size(), cols = grid[0].size();
    if (grid[0][0] == 1) return -1;
    vector<vector<bool>> seen(rows, vector<bool>(cols, false));
    queue<array<int, 3>> q;                   // row, col, distance
    q.push({0, 0, 0});
    seen[0][0] = true;
    int moves[4][2] = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
    while (!q.empty()) {
        auto [r, c, dist] = q.front();
        q.pop();
        if (r == rows - 1 && c == cols - 1) return dist;
        for (auto& m : moves) {
            int nr = r + m[0], nc = c + m[1];
            if (nr < 0 || nc < 0 || nr >= rows || nc >= cols) continue;
            if (grid[nr][nc] == 1 || seen[nr][nc]) continue;
            seen[nr][nc] = true;              // mark when you add it, not when you pop it
            q.push({nr, nc, dist + 1});
        }
    }
    return -1;
}
```

</details>

### An order that respects prerequisites

<!-- template: graph-topo -->
<details open>
<summary><b>Python</b></summary>

```python
from collections import deque

def build_order(n: int, needs: list[tuple[int, int]]) -> list[int]:
    after = [[] for _ in range(n)]
    waiting = [0] * n                 # unfinished prerequisites per task
    for task, first in needs:         # "first" must happen before "task"
        after[first].append(task)
        waiting[task] += 1
    ready = deque(i for i in range(n) if waiting[i] == 0)
    order = []
    while ready:
        cur = ready.popleft()
        order.append(cur)
        for nxt in after[cur]:
            waiting[nxt] -= 1
            if waiting[nxt] == 0:
                ready.append(nxt)
    return order if len(order) == n else []   # a short order means a cycle
```

</details>

<details>
<summary><b>JavaScript</b></summary>

```javascript
function buildOrder(n, needs) {
  const after = Array.from({ length: n }, () => []);
  const waiting = new Array(n).fill(0);     // unfinished prerequisites per task
  for (const [task, first] of needs) {      // "first" must happen before "task"
    after[first].push(task);
    waiting[task]++;
  }
  const order = [];                         // doubles as the queue
  for (let i = 0; i < n; i++) if (waiting[i] === 0) order.push(i);
  for (let i = 0; i < order.length; i++) {
    for (const next of after[order[i]]) {
      if (--waiting[next] === 0) order.push(next);
    }
  }
  return order.length === n ? order : [];   // a short order means a cycle
}
```

</details>

<details>
<summary><b>Java</b></summary>

```java
List<Integer> buildOrder(int n, int[][] needs) {
    List<List<Integer>> after = new ArrayList<>();
    for (int i = 0; i < n; i++) after.add(new ArrayList<>());
    int[] waiting = new int[n];           // unfinished prerequisites per task
    for (int[] e : needs) {               // e[1] must happen before e[0]
        after.get(e[1]).add(e[0]);
        waiting[e[0]]++;
    }
    Queue<Integer> ready = new ArrayDeque<>();
    for (int i = 0; i < n; i++) if (waiting[i] == 0) ready.add(i);
    List<Integer> order = new ArrayList<>();
    while (!ready.isEmpty()) {
        int cur = ready.poll();
        order.add(cur);
        for (int next : after.get(cur)) {
            if (--waiting[next] == 0) ready.add(next);
        }
    }
    return order.size() == n ? order : List.of();  // a short order means a cycle
}
```

</details>

<details>
<summary><b>C++</b></summary>

```cpp
vector<int> buildOrder(int n, const vector<vector<int>>& needs) {
    vector<vector<int>> after(n);
    vector<int> waiting(n, 0);            // unfinished prerequisites per task
    for (auto& e : needs) {               // e[1] must happen before e[0]
        after[e[1]].push_back(e[0]);
        waiting[e[0]]++;
    }
    queue<int> ready;
    for (int i = 0; i < n; i++) if (waiting[i] == 0) ready.push(i);
    vector<int> order;
    while (!ready.empty()) {
        int cur = ready.front();
        ready.pop();
        order.push_back(cur);
        for (int next : after[cur]) {
            if (--waiting[next] == 0) ready.push(next);
        }
    }
    if ((int)order.size() < n) return {};  // a short order means a cycle
    return order;
}
```

</details>

## Common mistakes

- Marking a place as visited when it leaves the queue. Mark it when it goes in, or it is added many times.
- Using DFS for the fewest steps. The first path it finds can be a long one.
- Forgetting that the graph may have several separate parts.

## When it is not this pattern

- Moves have different costs: use [Dijkstra](dijkstra.md).
- Connections are added over time and you only ask who is connected: use [union-find](union-find.md).

## Practice

In a sensible order, starting with the plainest.

1. [Number of Islands](https://leetcode.com/problems/number-of-islands/) (Medium)
2. [Rotting Oranges](https://leetcode.com/problems/rotting-oranges/) (Medium)
3. [Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) (Medium)
4. [Word Ladder](https://leetcode.com/problems/word-ladder/) (Hard)
5. [Clone Graph](https://leetcode.com/problems/clone-graph/) (Medium)

---

← [Tree recursion](tree-recursion.md) &nbsp;·&nbsp; [All patterns](../README.md#the-15-patterns) &nbsp;·&nbsp; [Dijkstra's algorithm](dijkstra.md) →
