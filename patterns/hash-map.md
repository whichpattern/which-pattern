# Hash map

Trade memory for speed. Remember what you have seen, and ask for it in one step.

![Hash map, step by step](../assets/hash-map.gif)

**Time** O(n) on average &nbsp;·&nbsp; **Memory** O(n)

## Clues in the problem

- You keep searching the same list for a partner, a duplicate or a match.
- You need counts or groups.
- The input is unsorted and you must return the original positions.

**Input size.** Up to 100,000 items, where a search inside a loop is too slow.

## Why it works

For each item, work out what would complete it, then look that up among the items already seen. Looking before storing means an item can never be paired with itself.

## Template

Find a pair in unsorted input.

<!-- template: hash-map -->
<details open>
<summary><b>Python</b></summary>

```python
def two_sum(nums: list[int], target: int) -> list[int]:
    seen = {}                            # value -> index
    for i, x in enumerate(nums):
        if target - x in seen:           # look up first
            return [seen[target - x], i]
        seen[x] = i                      # then store
    return []
```

</details>

<details>
<summary><b>JavaScript</b></summary>

```javascript
function twoSum(nums, target) {
  const seen = new Map();                // value -> index
  for (let i = 0; i < nums.length; i++) {
    const need = target - nums[i];
    if (seen.has(need)) return [seen.get(need), i];  // look up first
    seen.set(nums[i], i);                // then store
  }
  return [];
}
```

</details>

<details>
<summary><b>Java</b></summary>

```java
int[] twoSum(int[] nums, int target) {
    Map<Integer, Integer> seen = new HashMap<>();   // value -> index
    for (int i = 0; i < nums.length; i++) {
        Integer j = seen.get(target - nums[i]);     // look up first
        if (j != null) return new int[] {j, i};
        seen.put(nums[i], i);                       // then store
    }
    return new int[0];
}
```

</details>

<details>
<summary><b>C++</b></summary>

```cpp
vector<int> twoSum(const vector<int>& nums, int target) {
    unordered_map<int, int> seen;                // value -> index
    for (int i = 0; i < (int)nums.size(); i++) {
        auto it = seen.find(target - nums[i]);   // look up first
        if (it != seen.end()) return {it->second, i};
        seen[nums[i]] = i;                       // then store
    }
    return {};
}
```

</details>

## Common mistakes

- Storing before looking, so an item matches itself.
- Choosing a key that is not the same for equal groups. For anagrams, use the sorted letters or the letter counts.
- Using a list as a key in Python. Turn it into a tuple.

## When it is not this pattern

- The data is already sorted and memory matters: use [two pointers](two-pointers.md).
- You need the nearest larger or smaller key: use a sorted structure or [binary search](binary-search.md).

## Practice

In a sensible order, starting with the plainest.

1. [Two Sum](https://leetcode.com/problems/two-sum/) (Easy)
2. [Group Anagrams](https://leetcode.com/problems/group-anagrams/) (Medium)
3. [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) (Medium)
4. [Valid Anagram](https://leetcode.com/problems/valid-anagram/) (Easy)
5. [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) (Medium)

---

← [Prefix sums](prefix-sums.md) &nbsp;·&nbsp; [All patterns](../README.md#the-15-patterns) &nbsp;·&nbsp; [Binary search](binary-search.md) →
