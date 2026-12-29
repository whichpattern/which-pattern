# Binary search

You need a yes or no question whose answer changes only once. Then half of the options disappear with every check.

![Binary search, step by step](../assets/binary-search.gif)

**Time** O(log n) checks &nbsp;·&nbsp; **Memory** O(1)

## Clues in the problem

- The input is sorted and you need a value or a position.
- You are asked for the smallest maximum, the largest minimum, or the least speed, size or time that still works.
- Checking one candidate is easy, but finding the best one directly is not.

**Input size.** Values up to 1,000,000,000 are a strong hint. You cannot try them all, but 30 halvings cover them.

## Why it works

Line up every candidate and imagine the answers: no, no, no, yes, yes, yes. You want the first yes. If the middle is a yes, the answer is there or to the left. If it is a no, the answer is to the right. The list does not have to exist in memory, so this also works on answers such as speeds and capacities.

## Template

### First position with a value of at least the target

<!-- template: search-boundary -->
<details open>
<summary><b>Python</b></summary>

```python
def first_at_least(nums: list[int], target: int) -> int:
    lo, hi = 0, len(nums)            # the answer is in [lo, hi]
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] >= target:      # yes: mid could be the answer, keep it
            hi = mid
        else:                        # no: the answer is after mid
            lo = mid + 1
    return lo                        # len(nums) if nothing qualifies
```

</details>

<details>
<summary><b>JavaScript</b></summary>

```javascript
function firstAtLeast(nums, target) {
  let lo = 0, hi = nums.length;    // the answer is in [lo, hi]
  while (lo < hi) {
    const mid = lo + Math.floor((hi - lo) / 2);
    if (nums[mid] >= target) {     // yes: mid could be the answer, keep it
      hi = mid;
    } else {                       // no: the answer is after mid
      lo = mid + 1;
    }
  }
  return lo;                       // nums.length if nothing qualifies
}
```

</details>

<details>
<summary><b>Java</b></summary>

```java
int firstAtLeast(int[] nums, int target) {
    int lo = 0, hi = nums.length;      // the answer is in [lo, hi]
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;  // avoids overflow
        if (nums[mid] >= target) {     // yes: mid could be the answer, keep it
            hi = mid;
        } else {                       // no: the answer is after mid
            lo = mid + 1;
        }
    }
    return lo;                         // nums.length if nothing qualifies
}
```

</details>

<details>
<summary><b>C++</b></summary>

```cpp
int firstAtLeast(const vector<int>& nums, int target) {
    int lo = 0, hi = nums.size();      // the answer is in [lo, hi]
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;  // avoids overflow
        if (nums[mid] >= target) {     // yes: mid could be the answer, keep it
            hi = mid;
        } else {                       // no: the answer is after mid
            lo = mid + 1;
        }
    }
    return lo;                         // nums.size() if nothing qualifies
}
```

</details>

### Smallest capacity that works

<!-- template: search-answer -->
<details open>
<summary><b>Python</b></summary>

```python
def min_capacity(weights: list[int], days: int) -> int:
    def fits(capacity: int) -> bool:         # can we finish with this capacity?
        used, load = 1, 0
        for w in weights:
            if load + w > capacity:
                used, load = used + 1, 0
            load += w
        return used <= days

    lo, hi = max(weights), sum(weights)      # smallest and largest useful answers
    while lo < hi:
        mid = (lo + hi) // 2
        if fits(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo
```

</details>

<details>
<summary><b>JavaScript</b></summary>

```javascript
function minCapacity(weights, days) {
  const fits = (capacity) => {       // can we finish with this capacity?
    let used = 1, load = 0;
    for (const w of weights) {
      if (load + w > capacity) {
        used++;
        load = 0;
      }
      load += w;
    }
    return used <= days;
  };

  let lo = 0, hi = 0;                // smallest and largest useful answers
  for (const w of weights) {
    lo = Math.max(lo, w);
    hi += w;
  }
  while (lo < hi) {
    const mid = lo + Math.floor((hi - lo) / 2);
    if (fits(mid)) hi = mid;
    else lo = mid + 1;
  }
  return lo;
}
```

</details>

<details>
<summary><b>Java</b></summary>

```java
int minCapacity(int[] weights, int days) {
    int lo = 0, hi = 0;                // smallest and largest useful answers
    for (int w : weights) {
        lo = Math.max(lo, w);
        hi += w;
    }
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        if (fits(weights, days, mid)) hi = mid;
        else lo = mid + 1;
    }
    return lo;
}

boolean fits(int[] weights, int days, int capacity) {
    int used = 1, load = 0;            // can we finish with this capacity?
    for (int w : weights) {
        if (load + w > capacity) {
            used++;
            load = 0;
        }
        load += w;
    }
    return used <= days;
}
```

</details>

<details>
<summary><b>C++</b></summary>

```cpp
int minCapacity(const vector<int>& weights, int days) {
    auto fits = [&](int capacity) {    // can we finish with this capacity?
        int used = 1, load = 0;
        for (int w : weights) {
            if (load + w > capacity) {
                used++;
                load = 0;
            }
            load += w;
        }
        return used <= days;
    };

    int lo = 0, hi = 0;                // smallest and largest useful answers
    for (int w : weights) {
        lo = max(lo, w);
        hi += w;
    }
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        if (fits(mid)) hi = mid;
        else lo = mid + 1;
    }
    return lo;
}
```

</details>

## Common mistakes

- Moving `hi` to `mid - 1` in this version, which can throw away the answer.
- Looping with `lo <= hi` while setting `hi = mid`, which never ends.
- Choosing limits that leave out the answer. The low limit for a capacity is the heaviest single item.

## When it is not this pattern

- The answers can flip between yes and no more than once.
- You need every match and not a boundary: a plain scan is simpler.

## Practice

In a sensible order, starting with the plainest.

1. [Binary Search](https://leetcode.com/problems/binary-search/) (Easy)
2. [Find First and Last Position of Element in Sorted Array](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/) (Medium)
3. [Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/) (Medium)
4. [Capacity to Ship Packages Within D Days](https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/) (Medium)
5. [Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/) (Medium)

---

← [Hash map](hash-map.md) &nbsp;·&nbsp; [All patterns](../README.md#the-15-patterns) &nbsp;·&nbsp; [Monotonic stack](monotonic-stack.md) →
