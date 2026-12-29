# Fast and slow pointers

Send two walkers down the list, one twice as fast. If there is a loop, the fast one catches the slow one.

![Fast and slow pointers, step by step](../assets/fast-slow-pointers.gif)

**Time** O(n) &nbsp;·&nbsp; **Memory** O(1)

## Clues in the problem

- A linked list and a request for constant memory.
- Finding a loop, the middle, or an item counted from the end.
- A process where each value leads to exactly one next value.

**Input size.** The size matters less here than the memory limit.

## Why it works

Inside a loop the gap between the walkers closes by one each step, so they must meet and cannot jump past each other. With no loop, the fast walker reaches the end while the slow one is at the middle.

## Template

Does the list have a loop?.

<!-- template: fast-slow -->
<details open>
<summary><b>Python</b></summary>

```python
# class ListNode: val, next
def has_cycle(head) -> bool:
    slow = fast = head
    while fast and fast.next:
        slow = slow.next                 # one step
        fast = fast.next.next            # two steps
        if slow is fast:
            return True                  # fast came round and caught up
    return False                         # fast fell off the end
```

</details>

<details>
<summary><b>JavaScript</b></summary>

```javascript
// node is { val, next } or null
function hasCycle(head) {
  let slow = head, fast = head;
  while (fast && fast.next) {
    slow = slow.next;                    // one step
    fast = fast.next.next;               // two steps
    if (slow === fast) return true;      // fast came round and caught up
  }
  return false;                          // fast fell off the end
}
```

</details>

<details>
<summary><b>Java</b></summary>

```java
// class ListNode { int val; ListNode next; }
boolean hasCycle(ListNode head) {
    ListNode slow = head, fast = head;
    while (fast != null && fast.next != null) {
        slow = slow.next;                // one step
        fast = fast.next.next;           // two steps
        if (slow == fast) return true;   // fast came round and caught up
    }
    return false;                        // fast fell off the end
}
```

</details>

<details>
<summary><b>C++</b></summary>

```cpp
// struct ListNode { int val; ListNode* next; };
bool hasCycle(ListNode* head) {
    ListNode *slow = head, *fast = head;
    while (fast && fast->next) {
        slow = slow->next;               // one step
        fast = fast->next->next;         // two steps
        if (slow == fast) return true;   // fast came round and caught up
    }
    return false;                        // fast fell off the end
}
```

</details>

## Common mistakes

- Checking `fast.next` without checking `fast` first.
- Comparing values where you should compare nodes.
- Expecting the meeting point to be the start of the loop. It usually is not. Restart one walker at the head and move both one step at a time to find it.

## When it is not this pattern

- Extra memory is allowed: a set of visited nodes is easier to get right.
- You need random access: copy the list into an array.

## Practice

In a sensible order, starting with the plainest.

1. [Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/) (Easy)
2. [Linked List Cycle II](https://leetcode.com/problems/linked-list-cycle-ii/) (Medium)
3. [Middle of the Linked List](https://leetcode.com/problems/middle-of-the-linked-list/) (Easy)
4. [Remove Nth Node from End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) (Medium)
5. [Find the Duplicate Number](https://leetcode.com/problems/find-the-duplicate-number/) (Medium)

---

← [Heap](heap.md) &nbsp;·&nbsp; [All patterns](../README.md#the-15-patterns) &nbsp;·&nbsp; [Intervals](intervals.md) →
