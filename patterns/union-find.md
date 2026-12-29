# Union-find

Give every group a leader. Two items are in the same group when they have the same leader.

![Union-find, step by step](../assets/union-find.gif)

**Time** close to O(n + m) &nbsp;·&nbsp; **Memory** O(n)

## Clues in the problem

- Connections arrive one at a time.
- You are asked how many groups there are, or whether two items are connected.
- You need the connection that creates a loop, or a cheapest network.

**Input size.** Up to 100,000 items and connections.

## Why it works

To join two groups, let one leader follow the other. While looking up a leader, point the items you pass closer to it. The chains stay so short that each lookup is close to constant time.

## Template

Count the groups.

<!-- template: union-find -->
<details open>
<summary><b>Python</b></summary>

```python
def count_groups(n: int, pairs: list[tuple[int, int]]) -> int:
    parent = list(range(n))
    size = [1] * n

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]   # shorten the path as you walk it
            x = parent[x]
        return x

    groups = n
    for a, b in pairs:
        a, b = find(a), find(b)
        if a == b:
            continue                        # already together: this pair closes a cycle
        if size[a] < size[b]:
            a, b = b, a
        parent[b] = a                       # the smaller group joins the bigger one
        size[a] += size[b]
        groups -= 1
    return groups
```

</details>

<details>
<summary><b>JavaScript</b></summary>

```javascript
function countGroups(n, pairs) {
  const parent = Array.from({ length: n }, (_, i) => i);
  const size = new Array(n).fill(1);
  const find = (x) => {
    while (parent[x] !== x) {
      parent[x] = parent[parent[x]];     // shorten the path as you walk it
      x = parent[x];
    }
    return x;
  };
  let groups = n;
  for (const [p, q] of pairs) {
    let a = find(p), b = find(q);
    if (a === b) continue;               // already together: this pair closes a cycle
    if (size[a] < size[b]) [a, b] = [b, a];
    parent[b] = a;                       // the smaller group joins the bigger one
    size[a] += size[b];
    groups--;
  }
  return groups;
}
```

</details>

<details>
<summary><b>Java</b></summary>

```java
int find(int[] parent, int x) {
    while (parent[x] != x) {
        parent[x] = parent[parent[x]];   // shorten the path as you walk it
        x = parent[x];
    }
    return x;
}

int countGroups(int n, int[][] pairs) {
    int[] parent = new int[n], size = new int[n];
    for (int i = 0; i < n; i++) { parent[i] = i; size[i] = 1; }
    int groups = n;
    for (int[] p : pairs) {
        int a = find(parent, p[0]), b = find(parent, p[1]);
        if (a == b) continue;            // already together: this pair closes a cycle
        if (size[a] < size[b]) { int t = a; a = b; b = t; }
        parent[b] = a;                   // the smaller group joins the bigger one
        size[a] += size[b];
        groups--;
    }
    return groups;
}
```

</details>

<details>
<summary><b>C++</b></summary>

```cpp
int findRoot(vector<int>& parent, int x) {
    while (parent[x] != x) {
        parent[x] = parent[parent[x]];   // shorten the path as you walk it
        x = parent[x];
    }
    return x;
}

int countGroups(int n, const vector<vector<int>>& pairs) {
    vector<int> parent(n), size(n, 1);
    for (int i = 0; i < n; i++) parent[i] = i;
    int groups = n;
    for (const auto& p : pairs) {
        int a = findRoot(parent, p[0]), b = findRoot(parent, p[1]);
        if (a == b) continue;            // already together: this pair closes a cycle
        if (size[a] < size[b]) swap(a, b);
        parent[b] = a;                   // the smaller group joins the bigger one
        size[a] += size[b];
        groups--;
    }
    return groups;
}
```

</details>

## Common mistakes

- Joining the items when you should join their leaders.
- Lowering the group count when both already had the same leader.
- Leaving out path shortening, which can make lookups slow.

## When it is not this pattern

- Connections can be removed: union-find cannot split groups. Try processing the events in reverse.
- You need the actual path between two items: use [BFS](graph-search.md).

## Practice

In a sensible order, starting with the plainest.

1. [Number of Provinces](https://leetcode.com/problems/number-of-provinces/) (Medium)
2. [Redundant Connection](https://leetcode.com/problems/redundant-connection/) (Medium)
3. [Accounts Merge](https://leetcode.com/problems/accounts-merge/) (Medium)
4. [Most Stones Removed with Same Row or Column](https://leetcode.com/problems/most-stones-removed-with-same-row-or-column/) (Medium)
5. [Min Cost to Connect All Points](https://leetcode.com/problems/min-cost-to-connect-all-points/) (Medium)

---

← [Dijkstra's algorithm](dijkstra.md) &nbsp;·&nbsp; [All patterns](../README.md#the-15-patterns) &nbsp;·&nbsp; [Backtracking](backtracking.md) →
