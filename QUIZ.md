# Name the pattern

Fifty short problems. For each one, say the pattern and the clue that gave it away before you open the answer. Do not write any code.

Ten at a time is plenty. If you miss one, open its page and read the clues again.

## 1 to 10

**1.** A playlist of up to 100,000 songs. Find the longest run of songs in a row with no artist repeated.

<details>
<summary>Answer</summary>

**[Sliding window](patterns/sliding-window.md).** A contiguous run, a longest, and a rule that only breaks when you add a song.

</details>

**2.** A sorted price list. Find two items that cost exactly the value of a gift card.

<details>
<summary>Answer</summary>

**[Two pointers](patterns/two-pointers.md).** Sorted input and a pair. The ends tell you which side to move.

</details>

**3.** A robot must cross a warehouse grid with blocked cells. Every move costs one unit of battery. What is the least it needs?

<details>
<summary>Answer</summary>

**[Graph search (BFS and DFS)](patterns/graph-search.md).** Equal steps and a fewest: BFS.

</details>

**4.** You have 18 parcels and one van with a weight limit. List every set of parcels that fills it exactly.

<details>
<summary>Answer</summary>

**[Backtracking](patterns/backtracking.md).** "Every set" and only 18 items.

</details>

**5.** A daily temperature log. For each day, how many days pass until a warmer one?

<details>
<summary>Answer</summary>

**[Monotonic stack](patterns/monotonic-stack.md).** The next bigger item for each position.

</details>

**6.** A bakery must finish its orders in 7 hours. Every oven setting is a whole number up to a billion. What is the slowest setting that still finishes on time?

<details>
<summary>Answer</summary>

**[Binary search](patterns/binary-search.md).** The smallest value that works. If one setting is fast enough, every faster one is too.

</details>

**7.** A log of account balance changes, some negative. How many stretches of days add up to exactly zero?

<details>
<summary>Answer</summary>

**[Prefix sums](patterns/prefix-sums.md).** An exact sum over contiguous stretches, with negative numbers.

</details>

**8.** Two million page views arrive one by one. At any moment, show the 10 longest visits so far.

<details>
<summary>Answer</summary>

**[Heap](patterns/heap.md).** A small k, and the data keeps arriving.

</details>

**9.** Roads have different tolls. Find the cheapest route from the depot to every town.

<details>
<summary>Answer</summary>

**[Dijkstra's algorithm](patterns/dijkstra.md).** Cheapest route, unequal costs, none negative.

</details>

**10.** Friend requests are accepted one at a time. After each one, report how many separate friend circles exist.

<details>
<summary>Answer</summary>

**[Union-find](patterns/union-find.md).** Groups that only merge.

</details>

## 11 to 20

**11.** A list of booked time slots, some overlapping. Produce the shortest list of busy periods.

<details>
<summary>Answer</summary>

**[Intervals](patterns/intervals.md).** Starts and ends that must be merged.

</details>

**12.** Stamps come in values 1, 7 and 10. What is the fewest stamps that make exactly 14?

<details>
<summary>Answer</summary>

**[Dynamic programming](patterns/dynamic-programming.md).** Greedy picks 10 and then four 1s. Two 7s is better, so you need to compare every last choice.

</details>

**13.** A linked list may loop back on itself. Decide whether it does, using constant memory.

<details>
<summary>Answer</summary>

**[Fast and slow pointers](patterns/fast-slow-pointers.md).** A linked list, a loop, and no extra memory.

</details>

**14.** Given a company tree, find the number of people in the longest chain from the director down.

<details>
<summary>Answer</summary>

**[Tree recursion](patterns/tree-recursion.md).** Ask each branch for its depth and add one.

</details>

**15.** A list of 100,000 words. Group the ones that use the same letters.

<details>
<summary>Answer</summary>

**[Hash map](patterns/hash-map.md).** Grouping by a shared key: the sorted letters.

</details>

**16.** Some university modules need others first. Give one order in which all can be taken.

<details>
<summary>Answer</summary>

**[Graph search (BFS and DFS)](patterns/graph-search.md).** An order with prerequisites: a topological sort.

</details>

**17.** A string of up to 1,000,000 letters. Find the shortest part that contains every vowel.

<details>
<summary>Answer</summary>

**[Sliding window](patterns/sliding-window.md).** The shortest contiguous stretch that meets a rule.

</details>

**18.** An array of 200,000 fixed readings and 200,000 questions of the form "what is the sum from day a to day b?"

<details>
<summary>Answer</summary>

**[Prefix sums](patterns/prefix-sums.md).** Many range sums on data that does not change.

</details>

**19.** Unsorted invoice amounts. Return the positions of two that add up to the payment received.

<details>
<summary>Answer</summary>

**[Hash map](patterns/hash-map.md).** Unsorted, and the original positions matter.

</details>

**20.** A thief cannot rob two neighbouring houses. What is the largest total?

<details>
<summary>Answer</summary>

**[Dynamic programming](patterns/dynamic-programming.md).** For each house, compare taking it with skipping it. The same smaller streets come up again.

</details>

## 21 to 30

**21.** Place 8 guards on a chessboard so that no two share a row, column or diagonal. List all layouts.

<details>
<summary>Answer</summary>

**[Backtracking](patterns/backtracking.md).** Every arrangement under rules, on a tiny board.

</details>

**22.** Find the first software version that contains a bug. Once a version is broken, all later ones are.

<details>
<summary>Answer</summary>

**[Binary search](patterns/binary-search.md).** No, no, no, yes, yes. You want the first yes.

</details>

**23.** Ten sorted log files must become one sorted file.

<details>
<summary>Answer</summary>

**[Heap](patterns/heap.md).** Keep the next line of each file in a heap and take the smallest.

</details>

**24.** Remove duplicates from a sorted array without using a second array.

<details>
<summary>Answer</summary>

**[Two pointers](patterns/two-pointers.md).** One pointer reads and one writes, in place.

</details>

**25.** A satellite photo is a grid of land and water. Count the islands.

<details>
<summary>Answer</summary>

**[Graph search (BFS and DFS)](patterns/graph-search.md).** Connected areas in a grid. Start a search from each land cell not visited yet.

</details>

**26.** A hiker crosses a height map. The effort of a route is its largest single climb. Find the easiest route.

<details>
<summary>Answer</summary>

**[Dijkstra's algorithm](patterns/dijkstra.md).** Always continue from the place reached with the least effort. The cost is a maximum and not a sum, and the argument still holds.

</details>

**27.** A network has one cable too many. Cables are listed in the order they were laid. Which is the first to close a loop?

<details>
<summary>Answer</summary>

**[Union-find](patterns/union-find.md).** The link whose two ends already have the same leader.

</details>

**28.** You may attend only one meeting at a time. From 50,000 meetings, what is the largest number you can attend?

<details>
<summary>Answer</summary>

**[Intervals](patterns/intervals.md).** Sort by end time and take each meeting that starts after the last one ended.

</details>

**29.** Find the middle station of a one-way train line stored as a linked list, in a single pass.

<details>
<summary>Answer</summary>

**[Fast and slow pointers](patterns/fast-slow-pointers.md).** When the fast walker reaches the end, the slow one is halfway.

</details>

**30.** In a family tree, find the closest shared ancestor of two people.

<details>
<summary>Answer</summary>

**[Tree recursion](patterns/tree-recursion.md).** Each branch reports which of the two it contains. The first node that hears about both is the answer.

</details>

## 31 to 40

**31.** For each bar in a histogram, how far left and right does it extend before meeting a shorter one?

<details>
<summary>Answer</summary>

**[Monotonic stack](patterns/monotonic-stack.md).** The next smaller item on both sides.

</details>

**32.** How many ways can you walk from one corner of a 100 by 100 grid to the other, moving only right or down?

<details>
<summary>Answer</summary>

**[Dynamic programming](patterns/dynamic-programming.md).** A number of ways, and each cell depends on two neighbours. Listing the paths would take forever.

</details>

**33.** Print every valid way to arrange 6 pairs of brackets.

<details>
<summary>Answer</summary>

**[Backtracking](patterns/backtracking.md).** "Every", with a small input and a rule that cuts branches early.

</details>

**34.** Split a book of 500 chapters among 5 readers, in order, so that the largest share is as small as possible.

<details>
<summary>Answer</summary>

**[Binary search](patterns/binary-search.md).** The smallest maximum. Guess a limit and check whether 5 readers are enough.

</details>

**35.** A string of digits. Find the longest stretch where one digit fills all but at most 3 places.

<details>
<summary>Answer</summary>

**[Sliding window](patterns/sliding-window.md).** The longest contiguous stretch with a budget of exceptions.

</details>

**36.** Has any visitor badge been scanned twice today?

<details>
<summary>Answer</summary>

**[Hash map](patterns/hash-map.md).** "Have I seen this before?"

</details>

**37.** Every minute, a lift door records people entering minus people leaving. Find the longest period with no net change.

<details>
<summary>Answer</summary>

**[Prefix sums](patterns/prefix-sums.md).** Equal running totals mark a stretch with sum zero. Remember the first position of each total.

</details>

**38.** Given heights of posts in a line, choose two that hold the most water between them.

<details>
<summary>Answer</summary>

**[Two pointers](patterns/two-pointers.md).** Start wide. Only moving the shorter post can help.

</details>

**39.** A stream of house prices. Report the median after every sale.

<details>
<summary>Answer</summary>

**[Heap](patterns/heap.md).** Two heaps, one for each half, with the middle at their tops.

</details>

**40.** A lock has four wheels and some combinations jam it. What is the fewest turns to open it?

<details>
<summary>Answer</summary>

**[Graph search (BFS and DFS)](patterns/graph-search.md).** Each combination is a place and each turn is an equal step.

</details>

## 41 to 50

**41.** Wires between towns have different prices. Connect all towns as cheaply as possible.

<details>
<summary>Answer</summary>

**[Union-find](patterns/union-find.md).** Take wires from cheapest to dearest, and skip those that would close a loop. That is Kruskal's algorithm.

</details>

**42.** A message passes between servers with different delays. When has every server received it?

<details>
<summary>Answer</summary>

**[Dijkstra's algorithm](patterns/dijkstra.md).** The cheapest route to each server. The answer is the largest of those.

</details>

**43.** How many edits turn one word of 1,000 letters into another?

<details>
<summary>Answer</summary>

**[Dynamic programming](patterns/dynamic-programming.md).** A best value over two prefixes, with about a million states.

</details>

**44.** Is a tree of numbers a valid search tree?

<details>
<summary>Answer</summary>

**[Tree recursion](patterns/tree-recursion.md).** Pass the allowed range down to each child.

</details>

**45.** How many meeting rooms are needed so that no booking is refused?

<details>
<summary>Answer</summary>

**[Intervals](patterns/intervals.md).** The largest number of bookings at once. Sort by start, and use a heap of end times.

</details>

**46.** A stock price list. For each day, how many days in a row up to and including it had a price no higher?

<details>
<summary>Answer</summary>

**[Monotonic stack](patterns/monotonic-stack.md).** A span back to the previous bigger item.

</details>

**47.** Take a number, replace it with the sum of its squared digits, and repeat. Does it ever reach 1? Use constant memory.

<details>
<summary>Answer</summary>

**[Fast and slow pointers](patterns/fast-slow-pointers.md).** Every value leads to exactly one next value, so it either reaches 1 or loops.

</details>

**48.** Count pairs of employees who share the same birthday, among 100,000.

<details>
<summary>Answer</summary>

**[Hash map](patterns/hash-map.md).** Count per day. Each new person pairs with everyone already counted on that day.

</details>

**49.** A sorted list of 3,000 numbers. Find every set of three that adds up to zero.

<details>
<summary>Answer</summary>

**[Two pointers](patterns/two-pointers.md).** Fix one number, then run two pointers over the rest.

</details>

**50.** A drone sees 1,000,000 readings and must report the largest average over any 500 in a row.

<details>
<summary>Answer</summary>

**[Sliding window](patterns/sliding-window.md).** A window of fixed size. Add the new reading and drop the old one.

</details>
