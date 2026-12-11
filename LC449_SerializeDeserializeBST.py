from typing import Optional

from common import TreeNode


class Codec:
    """Format: "(left)val(right)", empty subtrees omitted. E.g. "(1)2(3)"."""

    def serialize(self, root: Optional[TreeNode]) -> str:
        """Encodes a tree to a single string."""
        if root is None:
            return ""
        res = str(root.val)
        left = self.serialize(root.left)
        right = self.serialize(root.right)
        if left:
            res = "(" + left + ")" + res
        if right:
            res = res + "(" + right + ")"
        return res

    def deserialize(self, data: str) -> Optional[TreeNode]:
        """Decodes your encoded data to tree."""
        if not data:
            return None
        n = len(data)
        index = 0
        left_part = ""
        if data[0] == "(":
            depth = 1
            index = 1
            while depth:
                if data[index] == "(":
                    depth += 1
                elif data[index] == ")":
                    depth -= 1
                index += 1
            left_part = data[1:index - 1]  # remove the outermost "(" and ")"
        start = index
        while index < n and data[index] != "(":
            index += 1
        root = TreeNode(int(data[start:index]))
        root.left = self.deserialize(left_part)
        if index != n:
            root.right = self.deserialize(data[index + 1:n - 1])
        return root
