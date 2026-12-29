# Tree recursion

Ask both children the same question, then combine their answers.

![Tree recursion, step by step](../assets/tree-recursion.gif)

**Time** O(n) &nbsp;·&nbsp; **Memory** O(height)

## Clues in the problem

- The input is a binary tree or a nested structure.
- The answer for a node depends on the answers of its children.
- Depth, balance, path sums, or a common ancestor.

**Input size.** Up to about 10,000 nodes. Check the depth, because a tree that is one long chain can exhaust the call stack.

## Why it works

Decide what one call returns and trust it for the children. Then only three things are left to write: the answer for an empty tree, the two calls, and how to combine them.

## Template

### Depth of a tree

<!-- template: tree-depth -->
<details open>
<summary><b>Python</b></summary>

```python
# class TreeNode: val, left, right
def max_depth(node) -> int:
    if node is None:
        return 0                         # 1. the smallest case
    left = max_depth(node.left)          # 2. trust the answer from each side
    right = max_depth(node.right)
    return 1 + max(left, right)          # 3. combine, then hand it up
```

</details>

<details>
<summary><b>JavaScript</b></summary>

```javascript
// node is { val, left, right } or null
function maxDepth(node) {
  if (!node) return 0;                   // 1. the smallest case
  const left = maxDepth(node.left);      // 2. trust the answer from each side
  const right = maxDepth(node.right);
  return 1 + Math.max(left, right);      // 3. combine, then hand it up
}
```

</details>

<details>
<summary><b>Java</b></summary>

```java
// class TreeNode { int val; TreeNode left, right; }
int maxDepth(TreeNode node) {
    if (node == null) return 0;          // 1. the smallest case
    int left = maxDepth(node.left);      // 2. trust the answer from each side
    int right = maxDepth(node.right);
    return 1 + Math.max(left, right);    // 3. combine, then hand it up
}
```

</details>

<details>
<summary><b>C++</b></summary>

```cpp
// struct TreeNode { int val; TreeNode *left, *right; };
int maxDepth(TreeNode* node) {
    if (!node) return 0;                 // 1. the smallest case
    int left = maxDepth(node->left);     // 2. trust the answer from each side
    int right = maxDepth(node->right);
    return 1 + max(left, right);         // 3. combine, then hand it up
}
```

</details>

### Work level by level

<!-- template: tree-levels -->
<details open>
<summary><b>Python</b></summary>

```python
from collections import deque

def level_sums(root) -> list[int]:
    sums = []
    queue = deque([root] if root else [])
    while queue:
        total = 0
        for _ in range(len(queue)):      # exactly the nodes of this level
            node = queue.popleft()
            total += node.val
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        sums.append(total)
    return sums
```

</details>

<details>
<summary><b>JavaScript</b></summary>

```javascript
function levelSums(root) {
  const sums = [];
  let level = root ? [root] : [];
  while (level.length) {
    let total = 0;
    const next = [];
    for (const node of level) {          // exactly the nodes of this level
      total += node.val;
      if (node.left) next.push(node.left);
      if (node.right) next.push(node.right);
    }
    sums.push(total);
    level = next;
  }
  return sums;
}
```

</details>

<details>
<summary><b>Java</b></summary>

```java
List<Integer> levelSums(TreeNode root) {
    List<Integer> sums = new ArrayList<>();
    Deque<TreeNode> queue = new ArrayDeque<>();
    if (root != null) queue.add(root);
    while (!queue.isEmpty()) {
        int total = 0;
        for (int left = queue.size(); left > 0; left--) {   // exactly this level
            TreeNode node = queue.poll();
            total += node.val;
            if (node.left != null) queue.add(node.left);
            if (node.right != null) queue.add(node.right);
        }
        sums.add(total);
    }
    return sums;
}
```

</details>

<details>
<summary><b>C++</b></summary>

```cpp
vector<int> levelSums(TreeNode* root) {
    vector<int> sums;
    queue<TreeNode*> q;
    if (root) q.push(root);
    while (!q.empty()) {
        int total = 0;
        for (int left = q.size(); left > 0; left--) {   // exactly this level
            TreeNode* node = q.front();
            q.pop();
            total += node->val;
            if (node->left) q.push(node->left);
            if (node->right) q.push(node->right);
        }
        sums.push_back(total);
    }
    return sums;
}
```

</details>

## Common mistakes

- Returning what the problem asks for when the parent needs something else. For the longest path, return the depth and keep the best path on the side.
- Checking a search tree by looking only at direct children. Pass down the allowed range.
- Forgetting the empty tree.

## When it is not this pattern

- The question is about levels or the nearest node: go level by level with a queue.
- Nodes can be reached in more than one way: treat it as a [graph](graph-search.md) and remember what you visited.

## Practice

In a sensible order, starting with the plainest.

1. [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) (Easy)
2. [Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/) (Easy)
3. [Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/) (Medium)
4. [Lowest Common Ancestor of a Binary Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/) (Medium)
5. [Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/) (Hard)

---

← [Intervals](intervals.md) &nbsp;·&nbsp; [All patterns](../README.md#the-15-patterns) &nbsp;·&nbsp; [Graph search (BFS and DFS)](graph-search.md) →
