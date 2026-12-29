# Monotonic stack

Keep a stack of items that are still waiting for an answer. When a bigger item arrives, it answers everything smaller on top.

![Monotonic stack, step by step](../assets/monotonic-stack.gif)

**Time** O(n) &nbsp;·&nbsp; **Memory** O(n)

## Clues in the problem

- "Next greater", "next smaller", "how many days until".
- Spans, visibility, or the largest rectangle.
- A brute force solution scans right from each position until something is bigger.

**Input size.** Up to 100,000 items.

## Why it works

The waiting items are always in falling order, because a smaller item would have been answered by the bigger one that came after it. Each item goes onto the stack once and leaves at most once, so the inner loop does not make it slow.

## Template

Next greater number.

<!-- template: mono-stack -->
<details open>
<summary><b>Python</b></summary>

```python
def next_greater(nums: list[int]) -> list[int]:
    answer = [-1] * len(nums)
    stack = []                           # indexes still waiting, values never rise
    for i, x in enumerate(nums):
        while stack and nums[stack[-1]] < x:
            answer[stack.pop()] = x      # x is the first bigger value for that index
        stack.append(i)
    return answer
```

</details>

<details>
<summary><b>JavaScript</b></summary>

```javascript
function nextGreater(nums) {
  const answer = new Array(nums.length).fill(-1);
  const stack = [];                      // indexes still waiting, values never rise
  for (let i = 0; i < nums.length; i++) {
    while (stack.length && nums[stack[stack.length - 1]] < nums[i]) {
      answer[stack.pop()] = nums[i];     // the first bigger value for that index
    }
    stack.push(i);
  }
  return answer;
}
```

</details>

<details>
<summary><b>Java</b></summary>

```java
int[] nextGreater(int[] nums) {
    int[] answer = new int[nums.length];
    Arrays.fill(answer, -1);
    Deque<Integer> stack = new ArrayDeque<>();   // indexes still waiting, values never rise
    for (int i = 0; i < nums.length; i++) {
        while (!stack.isEmpty() && nums[stack.peek()] < nums[i]) {
            answer[stack.pop()] = nums[i];       // the first bigger value for that index
        }
        stack.push(i);
    }
    return answer;
}
```

</details>

<details>
<summary><b>C++</b></summary>

```cpp
vector<int> nextGreater(const vector<int>& nums) {
    vector<int> answer(nums.size(), -1);
    vector<int> waiting;                         // indexes, values never rise
    for (int i = 0; i < (int)nums.size(); i++) {
        while (!waiting.empty() && nums[waiting.back()] < nums[i]) {
            answer[waiting.back()] = nums[i];    // the first bigger value for that index
            waiting.pop_back();
        }
        waiting.push_back(i);
    }
    return answer;
}
```

</details>

## Common mistakes

- Storing values when you need distances. Store positions.
- Mixing up strict and loose comparison when there are equal values.
- Forgetting the items still on the stack at the end. They have no answer.

## When it is not this pattern

- You need the maximum of every window of size k: use a monotonic queue, which also drops items from the front.
- You need the largest items overall and not the next one: use a [heap](heap.md).

## Practice

In a sensible order, starting with the plainest.

1. [Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) (Medium)
2. [Next Greater Element I](https://leetcode.com/problems/next-greater-element-i/) (Easy)
3. [Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/) (Hard)
4. [Online Stock Span](https://leetcode.com/problems/online-stock-span/) (Medium)
5. [Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) (Hard)

---

← [Binary search](binary-search.md) &nbsp;·&nbsp; [All patterns](../README.md#the-15-patterns) &nbsp;·&nbsp; [Heap](heap.md) →
