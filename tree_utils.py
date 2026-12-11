"""Helpers ported from Solution.java: build a binary tree from a string and print it."""
from typing import Optional

from common import TreeNode, build_tree


def generate_tree(s: str) -> Optional[TreeNode]:
    """Format: "1 2 3 null 4 null 5"

              1
          2       3
      null  4  null  5
    """
    if not s:
        return None
    return build_tree([None if w == "null" else int(w) for w in s.split()])


def print_tree(root: Optional[TreeNode]) -> None:
    """Print the tree level by level."""
    if root is None:
        print("null")
        return
    level = [root]
    while level:
        print(" ".join(str(n.val) for n in level))
        level = [c for n in level for c in (n.left, n.right) if c is not None]


if __name__ == "__main__":
    from LC247_StrobogrammaticNumberII import Solution

    print(Solution().findStrobogrammatic(4))
    print_tree(generate_tree("1 2 3 null 4 null 5"))
