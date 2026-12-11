# AdventofCode_2026

My Python solutions to [Advent of Code 2026](https://adventofcode.com/2026), with notes on the data structures and algorithms each day uses.

| Day | Puzzle | Concepts |
|---|---|---|
| [1](day1/day1.py) | Most and least common numbers | Hash map counting, top-k with a heap |
| [2](day2/day2.py) | Fulminating Farmland | Modular arithmetic, greedy, count array |

---

## Day 1

### Hash map for counting frequencies
`Counter(numbers)` maps each number to how many times it appears.
- One pass, O(1) average per update, so O(n) in total. Counting by rescanning the list for each number would be O(n²).
- Same pattern as: anagram checks, two-sum, finding duplicates, majority element, first non-repeating character.

### Top-k selection with a heap
`most_common(3)` and `heapq.nsmallest(3, ...)` find the top 3 without sorting everything.
- A heap of at most k items gives O(u log k) for u unique values, compared with O(u log u) for a full sort.
- The smallest (or largest) item is always at the root: O(1) to peek, O(log k) to remove.
- Same pattern as: k most frequent elements, k closest points, merging k sorted lists, Dijkstra.

### Custom sort keys
`key=lambda x: x[1]` orders `(number, count)` pairs by count. Choosing what to compare on comes up constantly in sorting and greedy problems.

### Notes
- `Counter` gives O(1) counting followed by one selection at the end. A `heapdict` keeps the min up to date while counts change, but each update costs O(log n). Here, counting first and selecting afterwards is the better fit.
- Ties: many numbers appear only once, so they tie for least common, and `nsmallest` returns whichever it reaches first. Ties are a common edge case in top-k problems.

**Practice:** LeetCode 347, Top K Frequent Elements.

---

## Day 2

### Modular arithmetic on a circular structure
The `roygbv` waypoints form a ring. `(target - cur) % 6` gives the forward distance with no `if` branches.
- `% n` wraps positions around the ring: 6 becomes 0, -1 becomes 5.
- In Python `%` is never negative for a positive n. In C++ and Java it can be.
- Same pattern as: circular arrays, ring buffers, the Josephus problem, rotating arrays, clock math.

### Greedy algorithms
Part 2 always takes the move that goes farthest right now and never revisits a choice.
- Here the puzzle states the rule. In harder problems the work is proving the local choice is also best overall.
- Same pattern as: interval scheduling, Huffman coding, jump game, gas station.

### A count array instead of sorting
My first version sorted the program in O(n log n). The final version uses `counts = [0] * 6`, one slot per color.
- With only a few possible values, counting into buckets beats comparison sorting: O(n) to build, O(1) per lookup.
- This is the idea behind counting sort, which runs in O(n + k) for k possible values.
- Day 1 needed a hash map because the keys could be any number. Here the keys are known and small (0 to 5), so a plain list is enough.

### Turning a simulation into a formula
The greedy walk always goes backward around the ring and visits each color once, so Part 2 reduces to `6·N − 6 + min(others)`. Write the simulation first to get a correct answer, then look for patterns and test any formula against it.

### Notes
My first Part 2 used two pointers over the sorted list. It got the right answer but was hard to follow. Two pointers fit best on sorted data where each step moves one pointer toward the other, as in two-sum on a sorted array or container with most water.

**Practice:** LeetCode 134, Gas Station; LeetCode 75, Sort Colors.
