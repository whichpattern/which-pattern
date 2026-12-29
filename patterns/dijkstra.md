# Dijkstra's algorithm

Always continue from the cheapest place you have not finished. Its cost can never improve later.

![Dijkstra's algorithm, step by step](../assets/dijkstra.gif)

**Time** O((V + E) log V) &nbsp;·&nbsp; **Memory** O(V + E)

## Clues in the problem

- A graph or grid whose steps have different costs, none of them negative.
- Cheapest, fastest, or least effort.
- BFS would work, except that the steps are not equal.

**Input size.** Up to about 100,000 edges.

## Why it works

Any other route to the cheapest unfinished place would have to pass through somewhere that already costs at least as much. With no negative steps, it cannot end up cheaper. So that place is final, and you move on.

## Template

Cheapest cost to every place.

<!-- template: dijkstra -->
<details open>
<summary><b>Python</b></summary>

```python
import heapq

def cheapest(n: int, edges: list[tuple[int, int, int]], start: int) -> list[int]:
    graph = [[] for _ in range(n)]
    for a, b, cost in edges:             # one-way, cost never negative
        graph[a].append((b, cost))
    best = [float("inf")] * n
    best[start] = 0
    heap = [(0, start)]
    while heap:
        dist, node = heapq.heappop(heap)  # the cheapest unfinished node
        if dist > best[node]:
            continue                      # an old, more expensive entry
        for nxt, cost in graph[node]:
            if dist + cost < best[nxt]:
                best[nxt] = dist + cost
                heapq.heappush(heap, (best[nxt], nxt))
    return [d if d < float("inf") else -1 for d in best]
```

</details>

<details>
<summary><b>JavaScript</b></summary>

```javascript
// Without a heap this scans for the cheapest node: O(n * n), fine for a few thousand nodes.
function cheapest(n, edges, start) {
  const graph = Array.from({ length: n }, () => []);
  for (const [a, b, cost] of edges) graph[a].push([b, cost]);  // one-way
  const best = new Array(n).fill(Infinity);
  const done = new Array(n).fill(false);
  best[start] = 0;
  for (let round = 0; round < n; round++) {
    let node = -1;
    for (let i = 0; i < n; i++) {
      if (!done[i] && best[i] < Infinity && (node < 0 || best[i] < best[node])) node = i;
    }
    if (node < 0) break;                 // nothing else can be reached
    done[node] = true;
    for (const [nxt, cost] of graph[node]) {
      best[nxt] = Math.min(best[nxt], best[node] + cost);
    }
  }
  return best.map((d) => (d < Infinity ? d : -1));
}
```

</details>

<details>
<summary><b>Java</b></summary>

```java
int[] cheapest(int n, int[][] edges, int start) {
    List<List<int[]>> graph = new ArrayList<>();
    for (int i = 0; i < n; i++) graph.add(new ArrayList<>());
    for (int[] e : edges) graph.get(e[0]).add(new int[] {e[1], e[2]});  // one-way
    int[] best = new int[n];
    Arrays.fill(best, Integer.MAX_VALUE);
    best[start] = 0;
    PriorityQueue<int[]> heap = new PriorityQueue<>((x, y) -> Integer.compare(x[0], y[0]));
    heap.add(new int[] {0, start});
    while (!heap.isEmpty()) {
        int[] top = heap.poll();               // the cheapest unfinished node
        int dist = top[0], node = top[1];
        if (dist > best[node]) continue;       // an old, more expensive entry
        for (int[] e : graph.get(node)) {
            if (dist + e[1] < best[e[0]]) {
                best[e[0]] = dist + e[1];
                heap.add(new int[] {best[e[0]], e[0]});
            }
        }
    }
    for (int i = 0; i < n; i++) if (best[i] == Integer.MAX_VALUE) best[i] = -1;
    return best;
}
```

</details>

<details>
<summary><b>C++</b></summary>

```cpp
vector<int> cheapest(int n, const vector<vector<int>>& edges, int start) {
    vector<vector<pair<int, int>>> graph(n);
    for (const auto& e : edges) graph[e[0]].push_back({e[1], e[2]});  // one-way
    vector<int> best(n, INT_MAX);
    best[start] = 0;
    priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> heap;
    heap.push({0, start});
    while (!heap.empty()) {
        auto [dist, node] = heap.top();        // the cheapest unfinished node
        heap.pop();
        if (dist > best[node]) continue;       // an old, more expensive entry
        for (auto [nxt, cost] : graph[node]) {
            if (dist + cost < best[nxt]) {
                best[nxt] = dist + cost;
                heap.push({best[nxt], nxt});
            }
        }
    }
    for (int& d : best) if (d == INT_MAX) d = -1;
    return best;
}
```

</details>

## Common mistakes

- Using it with negative costs. Use Bellman-Ford there.
- Not skipping old entries that come out of the heap after a better one was found.
- Marking a place as finished when it is added. It is finished when it comes out.

## When it is not this pattern

- All steps cost the same: plain [BFS](graph-search.md) is simpler and faster.
- You need the cheapest cost between all pairs and there are only a few hundred nodes: use Floyd-Warshall.

## Practice

In a sensible order, starting with the plainest.

1. [Network Delay Time](https://leetcode.com/problems/network-delay-time/) (Medium)
2. [Path with Minimum Effort](https://leetcode.com/problems/path-with-minimum-effort/) (Medium)
3. [Swim in Rising Water](https://leetcode.com/problems/swim-in-rising-water/) (Hard)
4. [Path with Maximum Probability](https://leetcode.com/problems/path-with-maximum-probability/) (Medium)
5. [Number of Ways to Arrive at Destination](https://leetcode.com/problems/number-of-ways-to-arrive-at-destination/) (Medium)

---

← [Graph search (BFS and DFS)](graph-search.md) &nbsp;·&nbsp; [All patterns](../README.md#the-15-patterns) &nbsp;·&nbsp; [Union-find](union-find.md) →
