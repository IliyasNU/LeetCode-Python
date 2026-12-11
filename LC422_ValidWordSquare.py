from typing import List

"""Vanilla method: brute force."""


class Solution:
    def validWordSquare(self, words: List[str]) -> bool:
        for i, word in enumerate(words):
            for j, ch in enumerate(word):
                # avoid out of boundary
                if j >= len(words) or i >= len(words[j]) or words[j][i] != ch:
                    return False
        return True
