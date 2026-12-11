from typing import List


class Solution:
    def shortestDistance(self, words: List[str], word1: str, word2: str) -> int:
        if not words:
            return 0
        min_dist = float("inf")
        prev_index = -1
        prev_word = 0  # 0 -- not found word1/word2 yet, 1 -- word1, 2 -- word2
        for i, w in enumerate(words):
            if w == word1:
                if prev_word == 2:
                    min_dist = min(min_dist, i - prev_index)
                prev_index, prev_word = i, 1
            elif w == word2:
                if prev_word == 1:
                    min_dist = min(min_dist, i - prev_index)
                prev_index, prev_word = i, 2
        return min_dist
