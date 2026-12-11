"""A minimal NestedInteger implementation (the interface LeetCode provides for
problems 339 / 364), so the solutions can be run locally."""
from __future__ import annotations

from typing import List, Optional, Union


class NestedInteger:
    def __init__(self, value: Union[int, List["NestedInteger"], None] = None):
        self._value = [] if value is None else value

    def isInteger(self) -> bool:
        return isinstance(self._value, int)

    def getInteger(self) -> Optional[int]:
        return self._value if self.isInteger() else None

    def getList(self) -> Optional[List["NestedInteger"]]:
        return None if self.isInteger() else self._value

    @classmethod
    def from_python(cls, obj) -> "NestedInteger":
        """Build from plain Python data, e.g. [[1, 1], 2, [1, 1]]."""
        if isinstance(obj, int):
            return cls(obj)
        return cls([cls.from_python(x) for x in obj])


def nested_list(obj) -> List[NestedInteger]:
    return [NestedInteger.from_python(x) for x in obj]
