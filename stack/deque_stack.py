"""collections.deque를 내부 버퍼로 사용하는 스택 구현."""
from __future__ import annotations

from collections import deque
from typing import Deque, Generic, TypeVar

from .stack import Stack

T = TypeVar("T")


class DequeStack(Stack[T], Generic[T]):
    """collections.deque를 내부 버퍼로 사용하는 스택 구현."""

    def __init__(self) -> None:
        self._data: Deque[T] = deque()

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
