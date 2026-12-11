from collections import Counter
from typing import List


class ValidWordAbbr:
    def __init__(self, dictionary: List[str]):
        self.word_count = Counter(dictionary)
        self.abbr_count = Counter(self._abbr(w) for w in dictionary)

    @staticmethod
    def _abbr(word: str) -> str:
        return word if len(word) <= 2 else f"{word[0]}{len(word) - 2}{word[-1]}"

    def isUnique(self, word: str) -> bool:
        """True if no *other* word in the dictionary has the same abbreviation."""
        return self.abbr_count[self._abbr(word)] == self.word_count[word]


# Your ValidWordAbbr object will be instantiated and called as such:
# vwa = ValidWordAbbr(dictionary)
# vwa.isUnique("word")
