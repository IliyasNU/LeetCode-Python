"""
Use a stack and traverse from the end of the string.
When encountering '?', pop the top two values in the stack and push back
the correct one based on the character before '?'.
"""


class Solution:
    def parseTernary(self, expression: str) -> str:
        stack = []
        i = len(expression) - 1
        while i >= 0:
            ch = expression[i]
            if ch == "?":
                first, second = stack.pop(), stack.pop()
                i -= 1
                stack.append(first if expression[i] == "T" else second)
            elif ch != ":":
                stack.append(ch)
            i -= 1
        return stack[-1] if stack else ""
