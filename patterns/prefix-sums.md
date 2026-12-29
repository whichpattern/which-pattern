# Prefix sums

Write down the running total after each item. The sum of any stretch is then one total minus another.

![Prefix sums, step by step](../assets/prefix-sums.gif)

**Time** O(n + q) &nbsp;·&nbsp; **Memory** O(n)

## Clues in the problem

- Many questions about the sum between two positions, on data that does not change.
- Counting stretches that add up to exactly k.
- There are negative numbers, so a sliding window will not work.

**Input size.** Up to 100,000 items and as many questions.

## Why it works

A stretch ending here has sum k exactly when some earlier running total equals the current total minus k. Keep a count of every total seen so far, and each position is answered with one lookup.

## Template

### Answer many range sums

<!-- template: prefix-range -->
<details open>
<summary><b>Python</b></summary>

```python
def range_sums(nums: list[int], queries: list[tuple[int, int]]) -> list[int]:
    prefix = [0]                          # prefix[i] = sum of the first i numbers
    for x in nums:
        prefix.append(prefix[-1] + x)
    # Sum of nums[lo..hi], both ends included.
    return [prefix[hi + 1] - prefix[lo] for lo, hi in queries]
```

</details>

<details>
<summary><b>JavaScript</b></summary>

```javascript
function rangeSums(nums, queries) {
  const prefix = [0];                    // prefix[i] = sum of the first i numbers
  for (const x of nums) prefix.push(prefix[prefix.length - 1] + x);
  // Sum of nums[lo..hi], both ends included.
  return queries.map(([lo, hi]) => prefix[hi + 1] - prefix[lo]);
}
```

</details>

<details>
<summary><b>Java</b></summary>

```java
long[] rangeSums(int[] nums, int[][] queries) {
    long[] prefix = new long[nums.length + 1];   // prefix[i] = sum of the first i numbers
    for (int i = 0; i < nums.length; i++) prefix[i + 1] = prefix[i] + nums[i];
    long[] out = new long[queries.length];
    for (int q = 0; q < queries.length; q++) {
        int lo = queries[q][0], hi = queries[q][1];
        out[q] = prefix[hi + 1] - prefix[lo];    // both ends included
    }
    return out;
}
```

</details>

<details>
<summary><b>C++</b></summary>

```cpp
vector<long long> rangeSums(const vector<int>& nums, const vector<vector<int>>& queries) {
    vector<long long> prefix(nums.size() + 1, 0);  // prefix[i] = sum of the first i numbers
    for (size_t i = 0; i < nums.size(); i++) prefix[i + 1] = prefix[i] + nums[i];
    vector<long long> out;
    for (const auto& q : queries) {
        out.push_back(prefix[q[1] + 1] - prefix[q[0]]);  // both ends included
    }
    return out;
}
```

</details>

### Count stretches with sum k

<!-- template: prefix-count -->
<details open>
<summary><b>Python</b></summary>

```python
def count_with_sum(nums: list[int], k: int) -> int:
    seen = {0: 1}                          # one empty prefix, before any number
    total = answer = 0
    for x in nums:
        total += x
        answer += seen.get(total - k, 0)   # look up first
        seen[total] = seen.get(total, 0) + 1   # then record
    return answer
```

</details>

<details>
<summary><b>JavaScript</b></summary>

```javascript
function countWithSum(nums, k) {
  const seen = new Map([[0, 1]]);            // one empty prefix, before any number
  let total = 0, answer = 0;
  for (const x of nums) {
    total += x;
    answer += seen.get(total - k) ?? 0;      // look up first
    seen.set(total, (seen.get(total) ?? 0) + 1);   // then record
  }
  return answer;
}
```

</details>

<details>
<summary><b>Java</b></summary>

```java
int countWithSum(int[] nums, int k) {
    Map<Integer, Integer> seen = new HashMap<>();
    seen.put(0, 1);                              // one empty prefix, before any number
    int total = 0, answer = 0;
    for (int x : nums) {
        total += x;
        answer += seen.getOrDefault(total - k, 0);   // look up first
        seen.merge(total, 1, Integer::sum);          // then record
    }
    return answer;
}
```

</details>

<details>
<summary><b>C++</b></summary>

```cpp
int countWithSum(const vector<int>& nums, int k) {
    unordered_map<int, int> seen{{0, 1}};        // one empty prefix, before any number
    int total = 0, answer = 0;
    for (int x : nums) {
        total += x;
        auto it = seen.find(total - k);          // look up first
        if (it != seen.end()) answer += it->second;
        seen[total]++;                           // then record
    }
    return answer;
}
```

</details>

## Common mistakes

- Leaving out the empty prefix. Start the counts with total 0 seen once.
- Recording the current total before looking up, which counts an empty stretch when k is 0.
- Overflow in Java and C++. Use a 64 bit type when the values are large.

## When it is not this pattern

- The numbers change between questions: use a Fenwick tree or a segment tree.
- You want the longest stretch and all numbers are positive: a [sliding window](sliding-window.md) needs less memory.

## Practice

In a sensible order, starting with the plainest.

1. [Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) (Medium)
2. [Range Sum Query: Immutable](https://leetcode.com/problems/range-sum-query-immutable/) (Easy)
3. [Contiguous Array](https://leetcode.com/problems/contiguous-array/) (Medium)
4. [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) (Medium)
5. [Subarray Sums Divisible by K](https://leetcode.com/problems/subarray-sums-divisible-by-k/) (Medium)

---

← [Sliding window](sliding-window.md) &nbsp;·&nbsp; [All patterns](../README.md#the-15-patterns) &nbsp;·&nbsp; [Hash map](hash-map.md) →
