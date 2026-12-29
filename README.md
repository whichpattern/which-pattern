# Which pattern is it?

**Learn to look at a coding problem and know what to reach for.**

![Four problems, the words that matter, and the pattern each one points to](assets/hero.gif)

You can know an algorithm well and still miss the moment to use it. This repo is about that step: reading the clues in the wording and the input size, before writing any code.

- **[The flowchart](#the-flowchart)**: from the problem to a pattern on one screen
- **[Input size](#read-the-input-size-first)**: what the limits are telling you
- **[15 patterns](#the-15-patterns)**: an animation, the clues, a template, and when *not* to use it
- **[Name the pattern](QUIZ.md)**: 50 short problems with hidden answers
- **[Cheat sheet](CHEATSHEET.md)**: everything on one page

Prefer to practice in the browser? [whichpattern.com](https://whichpattern.com) is the free website for this repo, with the same patterns, an interactive quiz and no sign-up.

Every template comes in Python, JavaScript, Java and C++, and [a test](tests/run.py) runs the code straight from the pages.

## The flowchart

![Flowchart from the kind of input to a pattern](assets/flowchart.png)

<details>
<summary>The same thing as text</summary>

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

</details>

## Read the input size first

The limits under a problem say how slow your solution may be. As a rough guide, a judge gets through about 100 million simple steps in a second or so. Python manages fewer.

| Largest n | Time you can afford | What that suggests |
| --- | --- | --- |
| 10 | O(n!) | Try every order: [backtracking](patterns/backtracking.md) |
| 20 | O(2^n) | Try every subset: [backtracking](patterns/backtracking.md), or [DP](patterns/dynamic-programming.md) over subsets |
| 500 | O(n^3) | DP over ranges, or all pairs of nodes |
| 5,000 | O(n^2) | Compare all pairs, or a two-dimensional [DP](patterns/dynamic-programming.md) |
| 100,000 | O(n log n) | Sort, [heap](patterns/heap.md), [binary search](patterns/binary-search.md) |
| 1,000,000 | O(n) | [Two pointers](patterns/two-pointers.md), [sliding window](patterns/sliding-window.md), [prefix sums](patterns/prefix-sums.md), [hash map](patterns/hash-map.md), [monotonic stack](patterns/monotonic-stack.md) |
| 1,000,000,000 or more | O(log n) or O(1) | [Binary search](patterns/binary-search.md) on the answer, or a formula |

Three habits help:

1. **Read the limits before the examples.** They rule out more ideas than anything else on the page.
2. **Look for the odd one out.** If n is 100,000 but k is at most 20, the answer probably does something expensive with k.
3. **Treat it as a hint, not a proof.** Small limits are sometimes only there to be kind.

## The 15 patterns

| | Pattern | Reach for it when you see |
| --- | --- | --- |
| 1 | [Two pointers](patterns/two-pointers.md) | Sorted input and a pair, a triple, or an in-place rewrite |
| 2 | [Sliding window](patterns/sliding-window.md) | Longest or shortest contiguous stretch that obeys a rule |
| 3 | [Prefix sums](patterns/prefix-sums.md) | Many range sums, or counting stretches with an exact sum |
| 4 | [Hash map](patterns/hash-map.md) | "Have I seen this before?", counting, or grouping by a key |
| 5 | [Binary search](patterns/binary-search.md) | Sorted input, or "the smallest value that works" |
| 6 | [Monotonic stack](patterns/monotonic-stack.md) | Next bigger or smaller item, or how far something extends |
| 7 | [Heap](patterns/heap.md) | Top k, merging sorted lists, or always the most urgent item |
| 8 | [Fast and slow pointers](patterns/fast-slow-pointers.md) | A linked list: loop, middle, or n-th from the end |
| 9 | [Intervals](patterns/intervals.md) | Starts and ends: merge, overlap, rooms needed |
| 10 | [Tree recursion](patterns/tree-recursion.md) | Depth, path, check or ancestor in a tree |
| 11 | [Graph search (BFS and DFS)](patterns/graph-search.md) | Grid, network, fewest steps, or an order with prerequisites |
| 12 | [Dijkstra's algorithm](patterns/dijkstra.md) | Cheapest route when steps have different costs |
| 13 | [Union-find](patterns/union-find.md) | Groups that merge over time, or the link that closes a loop |
| 14 | [Backtracking](patterns/backtracking.md) | Every combination, order or arrangement, with small input |
| 15 | [Dynamic programming](patterns/dynamic-programming.md) | Best value or number of ways, over many choices |

## How to use this

1. Read one pattern page and watch the animation until you can predict the next step.
2. Close it, and write the template from memory.
3. Solve two of the practice problems.
4. After four or five patterns, start on the [quiz](QUIZ.md). Mixing them up is what trains you to choose.

## Run the tests

```
python3 tests/run.py
```

The test takes the code blocks out of the pages, compares Python with slow and simple solutions on random input, and checks that the other languages agree. It needs only Python. Languages that are not installed are skipped.

## Contributing

Corrections, translations and new languages are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE). Use the text, code and pictures however you like.
