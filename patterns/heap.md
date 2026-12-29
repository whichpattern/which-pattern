# Heap

A heap hands you the smallest item at any moment, without keeping the rest in order.

![Heap, step by step](../assets/heap.gif)

**Time** O(n log k) &nbsp;·&nbsp; **Memory** O(k)

## Clues in the problem

- "k largest", "k closest", "k most frequent".
- Several sorted lists that must become one.
- Items keep arriving, and you always need the best one so far.

**Input size.** n is large and k is much smaller, or the data arrives over time.

## Why it works

To keep the k largest, use a heap with the smallest on top. That top item is the weakest one you are holding, so it is the only one a new item has to beat.

## Template

k-th largest number.

<!-- template: heap-top-k -->
<details open>
<summary><b>Python</b></summary>

```python
import heapq

def kth_largest(nums: list[int], k: int) -> int:
    heap = []                            # the k largest so far, smallest on top
    for x in nums:
        heapq.heappush(heap, x)
        if len(heap) > k:
            heapq.heappop(heap)          # drop the smallest of the k + 1
    return heap[0]
```

</details>

<details>
<summary><b>JavaScript</b></summary>

```javascript
// JavaScript has no built-in heap, so this is a small one you can write from memory.
class MinHeap {
  a = [];
  get size() { return this.a.length; }
  peek() { return this.a[0]; }
  push(x) {
    const a = this.a;
    let i = a.push(x) - 1;
    while (i > 0) {
      const parent = (i - 1) >> 1;
      if (a[parent] <= a[i]) break;
      [a[parent], a[i]] = [a[i], a[parent]];
      i = parent;
    }
  }
  pop() {
    const a = this.a, top = a[0], last = a.pop();
    if (a.length) {
      a[0] = last;
      for (let i = 0; ; ) {
        let small = i;
        for (const child of [2 * i + 1, 2 * i + 2]) {
          if (child < a.length && a[child] < a[small]) small = child;
        }
        if (small === i) break;
        [a[small], a[i]] = [a[i], a[small]];
        i = small;
      }
    }
    return top;
  }
}

function kthLargest(nums, k) {
  const heap = new MinHeap();            // the k largest so far, smallest on top
  for (const x of nums) {
    heap.push(x);
    if (heap.size > k) heap.pop();       // drop the smallest of the k + 1
  }
  return heap.peek();
}
```

</details>

<details>
<summary><b>Java</b></summary>

```java
int kthLargest(int[] nums, int k) {
    PriorityQueue<Integer> heap = new PriorityQueue<>();  // the k largest, smallest on top
    for (int x : nums) {
        heap.add(x);
        if (heap.size() > k) heap.poll();                 // drop the smallest of the k + 1
    }
    return heap.peek();
}
```

</details>

<details>
<summary><b>C++</b></summary>

```cpp
int kthLargest(const vector<int>& nums, int k) {
    // greater<int> puts the smallest on top. The default is the largest.
    priority_queue<int, vector<int>, greater<int>> heap;
    for (int x : nums) {
        heap.push(x);
        if ((int)heap.size() > k) heap.pop();   // drop the smallest of the k + 1
    }
    return heap.top();
}
```

</details>

## Common mistakes

- Using the wrong kind of heap. The k largest need a min heap.
- Sorting again after every insert.
- Subtracting numbers in a Java or C++ comparator, which can overflow.

## When it is not this pattern

- Everything is available and k is close to n: just sort.
- You must remove arbitrary items: use a balanced tree or mark items as removed.

## Practice

In a sensible order, starting with the plainest.

1. [Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/) (Medium)
2. [K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/) (Medium)
3. [Merge K Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/) (Hard)
4. [Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/) (Hard)
5. [Task Scheduler](https://leetcode.com/problems/task-scheduler/) (Medium)

---

← [Monotonic stack](monotonic-stack.md) &nbsp;·&nbsp; [All patterns](../README.md#the-15-patterns) &nbsp;·&nbsp; [Fast and slow pointers](fast-slow-pointers.md) →
