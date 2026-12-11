from typing import Optional

from common import TreeNode


class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        dummy = TreeNode(0, root)
        prev, cur = dummy, root
        while cur is not None and cur.val != key:
            prev = cur
            cur = cur.right if cur.val < key else cur.left
        if cur is None:  # key not found in BST
            return dummy.left

        if cur.right is None:
            replacement = cur.left
        else:
            # replace with the smallest node of the right subtree (in-order successor)
            succ_parent, succ = cur, cur.right
            while succ.left is not None:
                succ_parent, succ = succ, succ.left
            if succ_parent is not cur:
                succ_parent.left = succ.right
                succ.right = cur.right
            succ.left = cur.left
            replacement = succ

        if prev.left is cur:
            prev.left = replacement
        else:
            prev.right = replacement
        return dummy.left
