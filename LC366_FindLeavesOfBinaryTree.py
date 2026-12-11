from collections import defaultdict
from typing import List, Optional

from common import TreeNode

"""
method1: topological sort (peel leaves by out-degree)
method2: use the height of each node to determine when it should be deleted.
"""


class Solution:
    # ------------- method 1 -------------
    def findLeaves(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root is None:
            return []
        parent = {root: None}
        out_degree = {}
        stack = [root]
        leaves = []
        while stack:
            node = stack.pop()
            children = [c for c in (node.left, node.right) if c is not None]
            out_degree[node] = len(children)
            if not children:
                leaves.append(node)
            for c in children:
                parent[c] = node
                stack.append(c)
        # keep left-to-right order of the leaves
        order = {node: i for i, node in enumerate(self._inorder(root))}
        res = []
        queue = sorted(leaves, key=order.get)
        while queue:
            res.append([n.val for n in queue])
            nxt = []
            for n in queue:
                p = parent[n]
                if p is not None:
                    out_degree[p] -= 1
                    if out_degree[p] == 0:
                        nxt.append(p)
            queue = sorted(nxt, key=order.get)
        return res

    @staticmethod
    def _inorder(root):
        stack, node = [], root
        while stack or node:
            while node:
                stack.append(node)
                node = node.left
            node = stack.pop()
            yield node
            node = node.right

    # ------------- method 2 -------------
    def findLeaves2(self, root: Optional[TreeNode]) -> List[List[int]]:
        by_height = defaultdict(list)

        def height(node: Optional[TreeNode]) -> int:
            if node is None:
                return 0
            h = 1 + max(height(node.left), height(node.right))
            by_height[h].append(node.val)
            return h

        height(root)
        return [by_height[h] for h in sorted(by_height)]
