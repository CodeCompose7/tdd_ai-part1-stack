from __future__ import annotations

from typing import Generic, TypeVar

from .stack import Stack

T = TypeVar("T")


class ListStack(Stack[T], Generic[T]):
    """Python 리스트를 내부 버퍼로 사용하는 스택 구현."""

    def __init__(self) -> None:
        self._data: list[T] = []

    def push(self, item: T) -> None:
        self._data.append(item)

    def pop(self) -> T:
        if not self._data:
            raise IndexError("pop from empty stack")
        return self._data.pop()

    def peek(self) -> T:
        if not self._data:
            raise IndexError("peek from empty stack")
        return self._data[-1]

    def is_empty(self) -> bool:
        return not self._data

    def size(self) -> int:
        return len(self._data)
