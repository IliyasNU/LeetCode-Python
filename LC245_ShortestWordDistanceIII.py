from typing import List

"""
Discuss two cases separately:
(1) word1 doesn't equal word2   (same as Shortest Word Distance I)
(2) word1 equals word2
"""


class Solution:
    def shortestWordDistance(self, words: List[str], word1: str, word2: str) -> int:
        if not words:
            return 0
        res = float("inf")
        prev_index, prev_word = -1, 0
        if word1 == word2:
            for i, w in enumerate(words):
                if w == word1:
                    if prev_index > -1:
                        res = min(res, i - prev_index)
                    prev_index = i
        else:
            for i, w in enumerate(words):
                if w == word1:
                    if prev_word == 2:
                        res = min(res, i - prev_index)
                    prev_index, prev_word = i, 1
                elif w == word2:
                    if prev_word == 1:
                        res = min(res, i - prev_index)
                    prev_index, prev_word = i, 2
        return res
