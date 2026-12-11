from typing import Optional

from common import TreeNode


class Solution:
    def closestValue(self, root: Optional[TreeNode], target: float) -> int:
        closest = root.val
        node = root
        while node is not None:
            if abs(node.val - target) < abs(closest - target):
                closest = node.val
            node = node.right if target > node.val else node.left
        return closest
