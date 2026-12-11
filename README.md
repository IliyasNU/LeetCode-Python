# LeetCode (Python)

A Python 3 rewrite of [jsjtzyy/LeetCode](https://github.com/jsjtzyy/LeetCode).
The original repository contains Java/C++ solutions and interview notes.

Each `LCxxx_ProblemName.java` / `.cpp` file is now `LCxxx_ProblemName.py`. The code follows
LeetCode's Python signatures, so a `Solution` class or the design class with the method names LeetCode uses.
Where the original Java had a bug or an unnecessarily complex workaround (TreeMap bookkeeping,
manual heaps, overflow handling, debug prints), the Python version uses the simpler idiomatic form.
The approach and comments are kept.

## Run the tests

```bash
pip install pytest
python -m pytest -q
```

## Contents

| # | Problem | Approach |
|---|---|---|
| 140 | [Word Break II](LC140_WordBreakII.py) | backtracking + memoization (also runnable interactively) |
| 156 | [Binary Tree Upside Down](LC156_BinaryTreeUpsideDown.py) | stack of the left spine |
| 159 | [Longest Substring with At Most Two Distinct Characters](LC159_LongestSubstringTwoDistinctChars.py) | sliding window |
| 170 | [Two Sum III - Data structure design](LC170_TwoSumIII_Design.py) | hash map of counts |
| 243 | [Shortest Word Distance](LC243_ShortestWordDistance.py) | one pass |
| 244 | [Shortest Word Distance II](LC244_ShortestWordDistanceII.py) | index lists + binary search |
| 245 | [Shortest Word Distance III](LC245_ShortestWordDistanceIII.py) | one pass, same-word case |
| 246 | [Strobogrammatic Number](LC246_StrobogrammaticNumber.py) | two pointers |
| 247 | [Strobogrammatic Number II](LC247_StrobogrammaticNumberII.py) | recursion |
| 249 | [Group Shifted Strings](LC249_GroupShiftedStrings.py) | difference key |
| 254 | [Factor Combinations](LC254_FactorCombinations.py) | backtracking |
| 256 | [Paint House](LC256_PaintHouse.py) | DP |
| 259 | [3Sum Smaller](LC259_3SumSmaller.py) | sort + two pointers (and the original hash map version) |
| 265 | [Paint House II](LC265_PaintHouseII.py) | DP keeping the two smallest |
| 266 | [Palindrome Permutation](LC266_PalindromePermutation.py) | odd-count set |
| 270 | [Closest Binary Search Tree Value](LC270_ClosestBinarySearchTreeValue.py) | BST walk |
| 276 | [Paint Fence](LC276_PaintFence.py) | combinatorics + DP |
| 280 | [Wiggle Sort](LC280_WiggleSort.py) | sort-and-swap / one pass |
| 281 | [Zigzag Iterator](LC281_ZigzagIterator.py) | two pointers |
| 288 | [Unique Word Abbreviation](LC288_UniqueWordAbbreviation.py) | counters |
| 293 | [Flip Game](LC293_FlipGame.py) | scan |
| 294 | [Flip Game II](LC294_FlipGameII.py) | game recursion + memo |
| 320 | [Generalized Abbreviation](LC320_GeneralizedAbbreviation.py) | BFS |
| 339 | [Nested List Weight Sum](LC339_NestedListWeightSum.py) | DFS |
| 340 | [Longest Substring with At Most K Distinct Characters](LC340_LongestSubstringKDistinctChars.py) | sliding window |
| 348 | [Design Tic-Tac-Toe](LC348_DesignTicTacToe.py) | row/col/diag sums |
| 356 | [Line Reflection](LC356_LineReflection.py) | point set |
| 359 | [Logger Rate Limiter](LC359_LoggerRateLimiter.py) | hash map |
| 360 | [Sort Transformed Array](LC360_SortTransformedArray.py) | two pointers, O(n) |
| 361 | [Bomb Enemy](LC361_BombEnemy.py) | four sweeps |
| 362 | [Design Hit Counter](LC362_DesignHitCounter.py) | deque |
| 364 | [Nested List Weight Sum II](LC364_NestedListWeightSumII.py) | BFS by level |
| 366 | [Find Leaves of Binary Tree](LC366_FindLeavesOfBinaryTree.py) | topological sort / heights |
| 369 | [Plus One Linked List](LC369_PlusOneLinkedList.py) | stack |
| 370 | [Range Addition](LC370_RangeAddition.py) | difference array |
| 408 | [Valid Word Abbreviation](LC408_ValidWordAbbreviation.py) | two pointers |
| 422 | [Valid Word Square](LC422_ValidWordSquare.py) | brute force |
| 434 | [Number of Segments in a String](LC434_NumberOfSegments.py) | split |
| 439 | [Ternary Expression Parser](LC439_TernaryExpressionParser.py) | stack from the right |
| 442 | [Find All Duplicates in an Array](LC442_FindAllDuplicates.py) | sign marking |
| 445 | [Add Two Numbers II](LC445_AddTwoNumbersII.py) | stacks |
| 449 | [Serialize and Deserialize BST](LC449_SerializeDeserializeBST.py) | parenthesized encoding |
| 450 | [Delete Node in a BST](LC450_DeleteNodeinBST.py) | successor replacement |
| 451 | [Sort Characters By Frequency](LC451_SortCharByFreq.py) | Counter |
| 474 | [Ones and Zeroes](LC474_OnesAndZeros.py) | 2-D knapsack DP |
| 481 | [Magical String](LC481_MagicalString.py) | simulation |
| 484 | [Find Permutation](LC484_FindPermutation.py) | reverse 'D' runs |
| 488 | [Zuma Game](LC488_ZumaGame.py) | backtracking + memo |
| 492 | [Construct the Rectangle](LC492_ConstructRectangle.py) | sqrt downwards |
| 494 | [Target Sum](LC494_TargetSum.py) | BFS over sums |
| 691 | [Stickers to Spell Word](LC691_StickersToSpellWord.py) | DFS + memo |

## Other files

* `common.py`: `ListNode`, `TreeNode` and helpers to build or print lists and trees (from `ListNode.java`, `TreeNode.java`).
* `nested_integer.py`: a local `NestedInteger` implementation for problems 339 and 364.
* `tree_utils.py`: `generate_tree` / `print_tree` (from `Solution.java`).
* `communication/`: the socket echo client/server example (from `Client.java` / `Server.java`).
* `notes/`
  * [Python cheat sheet for interview](notes/Python_cheat_sheet_for_interview.md): the Java and C++ cheat sheets, rewritten for Python.
  * [Python Concurrency](notes/Python_Concurrency.md): the Java Concurrency notes, rewritten for Python (threading, GIL, Condition, queues, ...).
  * [Fundamental Concept](notes/Fundamental_Concept.md), [DB SQL cheat sheet](notes/DB_SQL_cheat_sheet_for_interview.md), [High Valuable Problems](notes/High_Valuable_Problems_and_Their_Solutions.md): language-independent notes, kept as they were.

## Notes from the original README

LC140 Word Break II: backtracking + memoization, caching both successful and failed cases.

Word Transform:

(1) "hit" and "cog", dict = ("hot", "dot", "dog", "lot", "log"), min step = 5;
    hit -> hot -> dot -> dog -> cog
