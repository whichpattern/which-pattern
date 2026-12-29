# Dynamic programming

Solve the small versions first, write the answers down, and build the big one from them.

![Dynamic programming, step by step](../assets/dynamic-programming.gif)

**Time** states x choices &nbsp;·&nbsp; **Memory** O(states)

## Clues in the problem

- "Fewest", "most", "how many ways" or "is it possible".
- Each choice changes what is left, and the same situations come up again.
- A greedy choice looks right but fails on a small example.

**Input size.** Often up to 1,000 or 5,000, or two sizes whose product is up to about 10,000,000.

## Why it works

Name what one table entry means in a full sentence. Then ask what the last choice could have been. With coins 1, 4 and 5, making 8 greedily gives 5 + 1 + 1 + 1, which is four coins. The table looks at every last coin and finds 4 + 4.

## Template

### Fewest coins for an amount

<!-- template: dp-one -->
<details open>
<summary><b>Python</b></summary>

```python
def fewest_coins(coins: list[int], amount: int) -> int:
    best = [0] + [float("inf")] * amount     # best[a] = fewest coins that make a
    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a:                    # use this coin last
                best[a] = min(best[a], best[a - coin] + 1)
    return best[amount] if best[amount] < float("inf") else -1
```

</details>

<details>
<summary><b>JavaScript</b></summary>

```javascript
function fewestCoins(coins, amount) {
  const best = new Array(amount + 1).fill(Infinity);  // best[a] = fewest coins that make a
  best[0] = 0;
  for (let a = 1; a <= amount; a++) {
    for (const coin of coins) {
      if (coin <= a) best[a] = Math.min(best[a], best[a - coin] + 1);
    }
  }
  return best[amount] < Infinity ? best[amount] : -1;
}
```

</details>

<details>
<summary><b>Java</b></summary>

```java
int fewestCoins(int[] coins, int amount) {
    int never = amount + 1;                  // more coins than any real answer
    int[] best = new int[amount + 1];        // best[a] = fewest coins that make a
    Arrays.fill(best, never);
    best[0] = 0;
    for (int a = 1; a <= amount; a++) {
        for (int coin : coins) {
            if (coin <= a) best[a] = Math.min(best[a], best[a - coin] + 1);
        }
    }
    return best[amount] == never ? -1 : best[amount];
}
```

</details>

<details>
<summary><b>C++</b></summary>

```cpp
int fewestCoins(const vector<int>& coins, int amount) {
    int never = amount + 1;                  // more coins than any real answer
    vector<int> best(amount + 1, never);     // best[a] = fewest coins that make a
    best[0] = 0;
    for (int a = 1; a <= amount; a++) {
        for (int coin : coins) {
            if (coin <= a) best[a] = min(best[a], best[a - coin] + 1);
        }
    }
    return best[amount] == never ? -1 : best[amount];
}
```

</details>

### Longest common subsequence

<!-- template: dp-two -->
<details open>
<summary><b>Python</b></summary>

```python
def common_length(a: str, b: str) -> int:
    # best[i][j] = answer for the first i letters of a and the first j of b
    best = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                best[i][j] = best[i - 1][j - 1] + 1              # use both letters
            else:
                best[i][j] = max(best[i - 1][j], best[i][j - 1])  # skip one
    return best[len(a)][len(b)]
```

</details>

<details>
<summary><b>JavaScript</b></summary>

```javascript
function commonLength(a, b) {
  // best[i][j] = answer for the first i letters of a and the first j of b
  const best = Array.from({ length: a.length + 1 }, () => new Array(b.length + 1).fill(0));
  for (let i = 1; i <= a.length; i++) {
    for (let j = 1; j <= b.length; j++) {
      best[i][j] = a[i - 1] === b[j - 1]
        ? best[i - 1][j - 1] + 1                       // use both letters
        : Math.max(best[i - 1][j], best[i][j - 1]);    // skip one
    }
  }
  return best[a.length][b.length];
}
```

</details>

<details>
<summary><b>Java</b></summary>

```java
int commonLength(String a, String b) {
    // best[i][j] = answer for the first i letters of a and the first j of b
    int[][] best = new int[a.length() + 1][b.length() + 1];
    for (int i = 1; i <= a.length(); i++) {
        for (int j = 1; j <= b.length(); j++) {
            best[i][j] = a.charAt(i - 1) == b.charAt(j - 1)
                ? best[i - 1][j - 1] + 1                       // use both letters
                : Math.max(best[i - 1][j], best[i][j - 1]);    // skip one
        }
    }
    return best[a.length()][b.length()];
}
```

</details>

<details>
<summary><b>C++</b></summary>

```cpp
int commonLength(const string& a, const string& b) {
    // best[i][j] = answer for the first i letters of a and the first j of b
    vector<vector<int>> best(a.size() + 1, vector<int>(b.size() + 1, 0));
    for (size_t i = 1; i <= a.size(); i++) {
        for (size_t j = 1; j <= b.size(); j++) {
            best[i][j] = a[i - 1] == b[j - 1]
                ? best[i - 1][j - 1] + 1                 // use both letters
                : max(best[i - 1][j], best[i][j - 1]);   // skip one
        }
    }
    return best[a.size()][b.size()];
}
```

</details>

## Common mistakes

- Starting to code before saying what an entry means.
- Using 0 for impossible states. Use a value larger than any real answer.
- Filling the table in an order that reads entries not written yet.

## When it is not this pattern

- You must list every solution: use [backtracking](backtracking.md).
- You can prove that the locally best choice is always safe: a greedy solution is shorter and faster.

## Practice

In a sensible order, starting with the plainest.

1. [Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) (Easy)
2. [Coin Change](https://leetcode.com/problems/coin-change/) (Medium)
3. [House Robber](https://leetcode.com/problems/house-robber/) (Medium)
4. [Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/) (Medium)
5. [Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/) (Medium)

---

← [Backtracking](backtracking.md) &nbsp;·&nbsp; [All patterns](../README.md#the-15-patterns)
