from typing import Optional

from common import ListNode


class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        s1, s2 = [], []
        while l1:
            s1.append(l1.val)
            l1 = l1.next
        while l2:
            s2.append(l2.val)
            l2 = l2.next
        head = None
        carry = 0
        while s1 or s2 or carry:
            total = (s1.pop() if s1 else 0) + (s2.pop() if s2 else 0) + carry
            carry, digit = divmod(total, 10)
            head = ListNode(digit, head)  # prepend
        return head
