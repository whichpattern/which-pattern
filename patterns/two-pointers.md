# Two pointers

Put one finger at each end of a sorted list. Every comparison tells you which finger has to move, so you never look at a pair twice.

![Two pointers, step by step](../assets/two-pointers.gif)

**Time** O(n) &nbsp;·&nbsp; **Memory** O(1)

## Clues in the problem

- The input is sorted, or sorting it first loses nothing.
- You want two or three items that meet a target.
- You must rewrite an array in place: remove, partition, reverse.
- Something is compared from both ends, such as a palindrome.

**Input size.** Usually up to 100,000 items, which rules out checking every pair.

## Why it works

Say the two ends add up to more than the target. The right number is already paired with the smallest number left, so it cannot work with anything else. Drop it. The same argument drops the left number when the sum is too small. Each step removes one item for good, which is why a single pass is enough.

## Template

Find a pair with a given sum.

<!-- template: two-pointers -->
<details open>
<summary><b>Python</b></summary>

```python
def pair_with_sum(nums: list[int], target: int) -> list[int]:
    left, right = 0, len(nums) - 1       # nums is sorted
    while left < right:
        total = nums[left] + nums[right]
        if total == target:
            return [left, right]
        if total < target:
            left += 1                    # too small: only a bigger left can help
        else:
            right -= 1                   # too big: only a smaller right can help
    return []
```

</details>

<details>
<summary><b>JavaScript</b></summary>

```javascript
function pairWithSum(nums, target) {
  let left = 0, right = nums.length - 1;   // nums is sorted
  while (left < right) {
    const total = nums[left] + nums[right];
    if (total === target) return [left, right];
    if (total < target) left++;            // too small: only a bigger left can help
    else right--;                          // too big: only a smaller right can help
  }
  return [];
}
```

</details>

<details>
<summary><b>Java</b></summary>

```java
int[] pairWithSum(int[] nums, int target) {
    int left = 0, right = nums.length - 1;   // nums is sorted
    while (left < right) {
        int total = nums[left] + nums[right];
        if (total == target) return new int[] {left, right};
        if (total < target) left++;          // too small: only a bigger left can help
        else right--;                        // too big: only a smaller right can help
    }
    return new int[0];
}
```

</details>

<details>
<summary><b>C++</b></summary>

```cpp
vector<int> pairWithSum(const vector<int>& nums, int target) {
    int left = 0, right = (int)nums.size() - 1;  // nums is sorted
    while (left < right) {
        int total = nums[left] + nums[right];
        if (total == target) return {left, right};
        if (total < target) left++;              // too small: only a bigger left can help
        else right--;                            // too big: only a smaller right can help
    }
    return {};
}
```

</details>

## Common mistakes

- Using it on unsorted input. The argument for dropping an item depends on the order.
- Writing `left <= right` when the two items must be different.
- Forgetting to skip equal values when the answer must not contain duplicates, as in three sum.

## When it is not this pattern

- You need the original positions and the input is unsorted: use a [hash map](hash-map.md).
- The answer is a contiguous stretch: use a [sliding window](sliding-window.md).

## Practice

In a sensible order, starting with the plainest.

1. [Two Sum II](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) (Medium)
2. [3Sum](https://leetcode.com/problems/3sum/) (Medium)
3. [Container with Most Water](https://leetcode.com/problems/container-with-most-water/) (Medium)
4. [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) (Easy)
5. [Sort Colors](https://leetcode.com/problems/sort-colors/) (Medium)

---

[All patterns](../README.md#the-15-patterns) &nbsp;·&nbsp; [Sliding window](sliding-window.md) →
