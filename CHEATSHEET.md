# Cheat sheet

## From the problem to the pattern

| The problem says | Try | Typical time |
| --- | --- | --- |
| Sorted input and a pair, a triple, or an in-place rewrite | [Two pointers](patterns/two-pointers.md) | O(n) |
| Longest or shortest contiguous stretch that obeys a rule | [Sliding window](patterns/sliding-window.md) | O(n) |
| Many range sums, or counting stretches with an exact sum | [Prefix sums](patterns/prefix-sums.md) | O(n + q) |
| "Have I seen this before?", counting, or grouping by a key | [Hash map](patterns/hash-map.md) | O(n) on average |
| Sorted input, or "the smallest value that works" | [Binary search](patterns/binary-search.md) | O(log n) checks |
| Next bigger or smaller item, or how far something extends | [Monotonic stack](patterns/monotonic-stack.md) | O(n) |
| Top k, merging sorted lists, or always the most urgent item | [Heap](patterns/heap.md) | O(n log k) |
| A linked list: loop, middle, or n-th from the end | [Fast and slow pointers](patterns/fast-slow-pointers.md) | O(n) |
| Starts and ends: merge, overlap, rooms needed | [Intervals](patterns/intervals.md) | O(n log n) |
| Depth, path, check or ancestor in a tree | [Tree recursion](patterns/tree-recursion.md) | O(n) |
| Grid, network, fewest steps, or an order with prerequisites | [Graph search (BFS and DFS)](patterns/graph-search.md) | O(V + E) |
| Cheapest route when steps have different costs | [Dijkstra's algorithm](patterns/dijkstra.md) | O((V + E) log V) |
| Groups that merge over time, or the link that closes a loop | [Union-find](patterns/union-find.md) | close to O(n + m) |
| Every combination, order or arrangement, with small input | [Backtracking](patterns/backtracking.md) | O(2^n) or O(n!) |
| Best value or number of ways, over many choices | [Dynamic programming](patterns/dynamic-programming.md) | states x choices |

## From the input size to the time you can afford

| Largest n | Time you can afford | What that suggests |
| --- | --- | --- |
| 10 | O(n!) | Try every order: backtracking |
| 20 | O(2^n) | Try every subset: backtracking, or DP over subsets |
| 500 | O(n^3) | DP over ranges, or all pairs of nodes |
| 5,000 | O(n^2) | Compare all pairs, or a two-dimensional DP |
| 100,000 | O(n log n) | Sort, heap, binary search |
| 1,000,000 | O(n) | Two pointers, sliding window, prefix sums, hash map, monotonic stack |
| 1,000,000,000 or more | O(log n) or O(1) | Binary search on the answer, or a formula |

## Pairs that are easy to mix up

| Is it | Or is it | Ask yourself |
| --- | --- | --- |
| Sliding window | Prefix sums | Can numbers be negative? Then prefix sums. |
| Two pointers | Hash map | Is it sorted, or may I sort it? Then two pointers. |
| BFS | Dijkstra | Do all steps cost the same? Then BFS. |
| BFS | Union-find | Do I need the path, or only who is connected? Only connected: union-find. |
| Backtracking | Dynamic programming | Do I need every answer, or only the best or the count? Only the best: DP. |
| Heap | Sorting | Do I need only k items, or does the data keep arriving? Then a heap. |
| Heap | Monotonic stack | Largest overall, or the next larger for each item? The next larger: stack. |

## When you are stuck

1. Say the slow solution out loud, with its running time.
2. Ask what it works out more than once.
3. Ask what would change if the input were sorted.
4. Check the input size again. Which running time is it asking for?
5. Solve an example of size 3 by hand and watch what you do.
