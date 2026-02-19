from typing import List
from exceptions import StackEmptyError


class Stack:

    def __init__(self) -> None:
        self._items: List[int] = []

    def push(self, item: int) -> None:
        self._items.append(item)

    def pop(self) -> int:
        if self.is_empty():
            raise StackEmptyError("The Stack is empty.")
        return self._items.pop()

    def top(self) -> int:
        if self.is_empty():
            raise StackEmptyError("The Stack is empty.")
        return self._items[-1]

    def is_empty(self) -> bool:
        return len(self._items) == 0

    def __repr__(self) -> str:
        return str(self._items)
