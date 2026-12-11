from typing import Optional

from common import TreeNode


class Solution:
    def upsideDownBinaryTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if root is None:
            return None
        stack = []
        tmp = root
        while tmp is not None:
            stack.append(tmp)
            tmp = tmp.left
        res = stack.pop()
        node = res
        while stack:
            tmp = stack.pop()
            node.right = tmp
            # pay attention to set None for the empty leaf !!!
            node.left = tmp.right if tmp.right is not None else None
            node = node.right
        node.left = None
        node.right = None
        return res
