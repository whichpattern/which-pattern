# Intervals

Sort by start. After that, each interval only has to be compared with the last one you kept.

![Intervals, step by step](../assets/intervals.gif)

**Time** O(n log n) &nbsp;·&nbsp; **Memory** O(n)

## Clues in the problem

- Meetings, bookings, ranges, or anything with a start and an end.
- Merging overlaps, inserting a range, or finding free time.
- Counting how many things happen at once.

**Input size.** Up to 100,000 intervals, so sorting is affordable and comparing all pairs is not.

## Why it works

After sorting, no later interval can start before the current one. If the current one starts after the last kept end, nothing that follows can touch that one either, so it is finished.

## Template

Merge overlapping intervals.

<!-- template: intervals -->
<details open>
<summary><b>Python</b></summary>

```python
def merge(intervals: list[list[int]]) -> list[list[int]]:
    merged = []
    for start, end in sorted(intervals):       # by start
        if merged and start <= merged[-1][1]:  # touches the last one kept
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged
```

</details>

<details>
<summary><b>JavaScript</b></summary>

```javascript
function merge(intervals) {
  const merged = [];
  for (const [start, end] of [...intervals].sort((a, b) => a[0] - b[0])) {  // by start
    const last = merged[merged.length - 1];
    if (last && start <= last[1]) {      // touches the last one kept
      last[1] = Math.max(last[1], end);
    } else {
      merged.push([start, end]);
    }
  }
  return merged;
}
```

</details>

<details>
<summary><b>Java</b></summary>

```java
int[][] merge(int[][] intervals) {
    int[][] sorted = intervals.clone();
    Arrays.sort(sorted, (a, b) -> Integer.compare(a[0], b[0]));   // by start
    List<int[]> merged = new ArrayList<>();
    for (int[] cur : sorted) {
        int[] last = merged.isEmpty() ? null : merged.get(merged.size() - 1);
        if (last != null && cur[0] <= last[1]) {   // touches the last one kept
            last[1] = Math.max(last[1], cur[1]);
        } else {
            merged.add(cur.clone());
        }
    }
    return merged.toArray(new int[0][]);
}
```

</details>

<details>
<summary><b>C++</b></summary>

```cpp
vector<vector<int>> mergeIntervals(vector<vector<int>> intervals) {
    sort(intervals.begin(), intervals.end());    // by start
    vector<vector<int>> merged;
    for (const auto& cur : intervals) {
        if (!merged.empty() && cur[0] <= merged.back()[1]) {   // touches the last one kept
            merged.back()[1] = max(merged.back()[1], cur[1]);
        } else {
            merged.push_back(cur);
        }
    }
    return merged;
}
```

</details>

## Common mistakes

- Setting the merged end to the new end. A short interval can sit inside a long one, so take the larger of the two.
- Not asking whether touching ends count as an overlap.
- Sorting by start when you want to keep the most intervals. That one needs sorting by end.

## When it is not this pattern

- You need the largest number of overlaps: sort the start and end events, or use a [heap](heap.md) of end times.
- The intervals have values and you want the best total: use [dynamic programming](dynamic-programming.md).

## Practice

In a sensible order, starting with the plainest.

1. [Merge Intervals](https://leetcode.com/problems/merge-intervals/) (Medium)
2. [Insert Interval](https://leetcode.com/problems/insert-interval/) (Medium)
3. [Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/) (Medium)
4. [Minimum Number of Arrows to Burst Balloons](https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons/) (Medium)
5. [Interval List Intersections](https://leetcode.com/problems/interval-list-intersections/) (Medium)

---

← [Fast and slow pointers](fast-slow-pointers.md) &nbsp;·&nbsp; [All patterns](../README.md#the-15-patterns) &nbsp;·&nbsp; [Tree recursion](tree-recursion.md) →
