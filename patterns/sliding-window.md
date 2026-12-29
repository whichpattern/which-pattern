# Sliding window

Keep a stretch of the input that obeys the rule. Grow it on the right, and shrink it from the left when the rule breaks.

![Sliding window, step by step](../assets/sliding-window.gif)

**Time** O(n) &nbsp;·&nbsp; **Memory** O(k)

## Clues in the problem

- The words "substring", "subarray" or "consecutive".
- You want the longest, the shortest, or the number of such stretches.
- Adding an item can only push the rule one way, and removing one can only push it back.

**Input size.** Up to 100,000 or 1,000,000 items. Checking every start and end would be far too slow.

## Why it works

The left edge never moves back. Once a stretch is broken, making it longer on the right cannot repair it, so the only useful move is to let go on the left. Both edges travel the array once.

## Template

### Longest stretch with no repeats

<!-- template: window-longest -->
<details open>
<summary><b>Python</b></summary>

```python
def longest_window(s: str) -> int:
    count = {}
    left = best = 0
    for right, ch in enumerate(s):
        count[ch] = count.get(ch, 0) + 1      # 1. take in the new item
        while count[ch] > 1:                  # 2. shrink while the rule is broken
            count[s[left]] -= 1
            left += 1
        best = max(best, right - left + 1)    # 3. the window is valid again
    return best
```

</details>

<details>
<summary><b>JavaScript</b></summary>

```javascript
function longestWindow(s) {
  const count = new Map();
  let left = 0, best = 0;
  for (let right = 0; right < s.length; right++) {
    const ch = s[right];
    count.set(ch, (count.get(ch) ?? 0) + 1);  // 1. take in the new item
    while (count.get(ch) > 1) {               // 2. shrink while the rule is broken
      count.set(s[left], count.get(s[left]) - 1);
      left++;
    }
    best = Math.max(best, right - left + 1);  // 3. the window is valid again
  }
  return best;
}
```

</details>

<details>
<summary><b>Java</b></summary>

```java
int longestWindow(String s) {
    Map<Character, Integer> count = new HashMap<>();
    int left = 0, best = 0;
    for (int right = 0; right < s.length(); right++) {
        char ch = s.charAt(right);
        count.merge(ch, 1, Integer::sum);         // 1. take in the new item
        while (count.get(ch) > 1) {               // 2. shrink while the rule is broken
            count.merge(s.charAt(left), -1, Integer::sum);
            left++;
        }
        best = Math.max(best, right - left + 1);  // 3. the window is valid again
    }
    return best;
}
```

</details>

<details>
<summary><b>C++</b></summary>

```cpp
int longestWindow(const string& s) {
    unordered_map<char, int> count;
    int left = 0, best = 0;
    for (int right = 0; right < (int)s.size(); right++) {
        count[s[right]]++;                    // 1. take in the new item
        while (count[s[right]] > 1) {         // 2. shrink while the rule is broken
            count[s[left]]--;
            left++;
        }
        best = max(best, right - left + 1);   // 3. the window is valid again
    }
    return best;
}
```

</details>

### Shortest stretch with a sum of at least the target

<!-- template: window-shortest -->
<details open>
<summary><b>Python</b></summary>

```python
def shortest_window(target: int, nums: list[int]) -> int:
    left = total = 0
    best = len(nums) + 1
    for right, x in enumerate(nums):
        total += x                              # 1. take in the new item
        while total >= target:                  # 2. shrink while the rule still holds
            best = min(best, right - left + 1)  # 3. record before letting go
            total -= nums[left]
            left += 1
    return best if best <= len(nums) else 0
```

</details>

<details>
<summary><b>JavaScript</b></summary>

```javascript
function shortestWindow(target, nums) {
  let left = 0, total = 0, best = nums.length + 1;
  for (let right = 0; right < nums.length; right++) {
    total += nums[right];                       // 1. take in the new item
    while (total >= target) {                   // 2. shrink while the rule still holds
      best = Math.min(best, right - left + 1);  // 3. record before letting go
      total -= nums[left];
      left++;
    }
  }
  return best <= nums.length ? best : 0;
}
```

</details>

<details>
<summary><b>Java</b></summary>

```java
int shortestWindow(int target, int[] nums) {
    int left = 0, best = nums.length + 1;
    long total = 0;
    for (int right = 0; right < nums.length; right++) {
        total += nums[right];                         // 1. take in the new item
        while (total >= target) {                     // 2. shrink while the rule still holds
            best = Math.min(best, right - left + 1);  // 3. record before letting go
            total -= nums[left];
            left++;
        }
    }
    return best <= nums.length ? best : 0;
}
```

</details>

<details>
<summary><b>C++</b></summary>

```cpp
int shortestWindow(int target, const vector<int>& nums) {
    int n = nums.size(), left = 0, best = n + 1;
    long long total = 0;
    for (int right = 0; right < n; right++) {
        total += nums[right];                    // 1. take in the new item
        while (total >= target) {                // 2. shrink while the rule still holds
            best = min(best, right - left + 1);  // 3. record before letting go
            total -= nums[left];
            left++;
        }
    }
    return best <= n ? best : 0;
}
```

</details>

## Common mistakes

- Recording the answer at the wrong time. For the longest, record after shrinking. For the shortest, record before each shrink.
- Using `if` where `while` is needed, when one new item can force several to leave.
- Using a sum rule when there are negative numbers. Growing the window no longer means a bigger sum.

## When it is not this pattern

- Negative numbers and an exact sum: use [prefix sums](prefix-sums.md).
- The items do not have to be next to each other: look at [dynamic programming](dynamic-programming.md).

## Practice

In a sensible order, starting with the plainest.

1. [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) (Medium)
2. [Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/) (Medium)
3. [Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/) (Medium)
4. [Permutation in String](https://leetcode.com/problems/permutation-in-string/) (Medium)
5. [Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/) (Hard)

---

← [Two pointers](two-pointers.md) &nbsp;·&nbsp; [All patterns](../README.md#the-15-patterns) &nbsp;·&nbsp; [Prefix sums](prefix-sums.md) →
