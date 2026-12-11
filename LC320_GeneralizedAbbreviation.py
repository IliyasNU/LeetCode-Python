from typing import List

"""BFS: process the word char by char; each partial abbreviation either keeps the
char or turns it into a count (merging with a trailing number)."""


class Solution:
    def generateAbbreviations(self, word: str) -> List[str]:
        # each state: (abbreviation built so far, trailing count not yet written)
        cur = [("", 0)]
        for ch in word:
            nxt = []
            for abbr, cnt in cur:
                nxt.append((abbr, cnt + 1))                            # abbreviate ch
                nxt.append((abbr + (str(cnt) if cnt else "") + ch, 0))  # keep ch
            cur = nxt
        return [abbr + (str(cnt) if cnt else "") for abbr, cnt in cur]
