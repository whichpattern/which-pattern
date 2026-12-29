# Backtracking

Choose, explore, undo. Try each option, and take it back before trying the next.

![Backtracking, step by step](../assets/backtracking.gif)

**Time** O(2^n) or O(n!) &nbsp;·&nbsp; **Memory** O(n) plus the results

## Clues in the problem

- The words "all", "every" or "generate".
- Combinations, orders, arrangements, or placing items under rules.
- A puzzle such as Sudoku or queens on a board.

**Input size.** Very small input. Around 20 items suggests every subset, and around 10 suggests every order.

## Why it works

You walk a tree of choices while holding one partial answer. Undoing the last choice brings you back to the fork. Stop early whenever the partial answer can no longer work, because that skips the whole branch below it.

## Template

Every group with a given sum.

<!-- template: backtracking -->
<details open>
<summary><b>Python</b></summary>

```python
def picks_with_sum(nums: list[int], target: int) -> list[list[int]]:
    result, chosen = [], []              # nums are positive

    def explore(i: int, left: int) -> None:
        if left == 0:
            result.append(chosen[:])     # copy it, chosen keeps changing
            return
        if i == len(nums) or left < 0:
            return                       # dead end: stop early
        chosen.append(nums[i])           # choose
        explore(i + 1, left - nums[i])   # explore
        chosen.pop()                     # undo
        explore(i + 1, left)             # the same, without nums[i]

    explore(0, target)
    return result
```

</details>

<details>
<summary><b>JavaScript</b></summary>

```javascript
function picksWithSum(nums, target) {
  const result = [], chosen = [];        // nums are positive
  const explore = (i, left) => {
    if (left === 0) {
      result.push([...chosen]);          // copy it, chosen keeps changing
      return;
    }
    if (i === nums.length || left < 0) return;  // dead end: stop early
    chosen.push(nums[i]);                // choose
    explore(i + 1, left - nums[i]);      // explore
    chosen.pop();                        // undo
    explore(i + 1, left);                // the same, without nums[i]
  };
  explore(0, target);
  return result;
}
```

</details>

<details>
<summary><b>Java</b></summary>

```java
List<List<Integer>> picksWithSum(int[] nums, int target) {
    List<List<Integer>> result = new ArrayList<>();
    explore(nums, 0, target, new ArrayList<>(), result);   // nums are positive
    return result;
}

void explore(int[] nums, int i, int left, List<Integer> chosen, List<List<Integer>> result) {
    if (left == 0) {
        result.add(new ArrayList<>(chosen));   // copy it, chosen keeps changing
        return;
    }
    if (i == nums.length || left < 0) return;  // dead end: stop early
    chosen.add(nums[i]);                                 // choose
    explore(nums, i + 1, left - nums[i], chosen, result);  // explore
    chosen.remove(chosen.size() - 1);                    // undo
    explore(nums, i + 1, left, chosen, result);          // the same, without nums[i]
}
```

</details>

<details>
<summary><b>C++</b></summary>

```cpp
void explore(const vector<int>& nums, int i, int left,
             vector<int>& chosen, vector<vector<int>>& result) {
    if (left == 0) {
        result.push_back(chosen);              // push_back makes the copy
        return;
    }
    if (i == (int)nums.size() || left < 0) return;     // dead end: stop early
    chosen.push_back(nums[i]);                         // choose
    explore(nums, i + 1, left - nums[i], chosen, result);  // explore
    chosen.pop_back();                                 // undo
    explore(nums, i + 1, left, chosen, result);        // the same, without nums[i]
}

vector<vector<int>> picksWithSum(const vector<int>& nums, int target) {
    vector<vector<int>> result;
    vector<int> chosen;
    explore(nums, 0, target, chosen, result);  // nums are positive
    return result;
}
```

</details>

## Common mistakes

- Saving the partial answer itself. Save a copy, since you keep changing it.
- Forgetting to undo one of the changes.
- Producing the same group in several orders. Pass a start position so you only look forward.

## When it is not this pattern

- You need the count or the best value, not the list: use [dynamic programming](dynamic-programming.md).
- The input is large. No amount of pruning is likely to save it.

## Practice

In a sensible order, starting with the plainest.

1. [Subsets](https://leetcode.com/problems/subsets/) (Medium)
2. [Permutations](https://leetcode.com/problems/permutations/) (Medium)
3. [Combination Sum](https://leetcode.com/problems/combination-sum/) (Medium)
4. [Word Search](https://leetcode.com/problems/word-search/) (Medium)
5. [N-Queens](https://leetcode.com/problems/n-queens/) (Hard)

---

← [Union-find](union-find.md) &nbsp;·&nbsp; [All patterns](../README.md#the-15-patterns) &nbsp;·&nbsp; [Dynamic programming](dynamic-programming.md) →
