from typing import Optional

from common import ListNode

"""
Considering several cases:
 (1) number = 9999...9 (may be larger than any fixed-size integer)
 (2) number = 19 where the MSB is not 9
 (3) number = 10 where the LSB is not 9
Use a stack to store all previous nodes.
"""


class Solution:
    def plusOne(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None:
            return None
        stack = []
        node = head
        while node:
            stack.append(node)
            node = node.next
        while stack:
            node = stack.pop()
            if node.val < 9:
                node.val += 1
                return head
            node.val = 0
        # all digits were 9
        return ListNode(1, head)
