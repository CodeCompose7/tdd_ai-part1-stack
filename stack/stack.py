"""스택 구현이 따라야 하는 제네릭 추상 인터페이스."""
from abc import ABC, abstractmethod
from typing import Generic, TypeVar

T = TypeVar("T")


class Stack(Generic[T], ABC):
    """스택 구현이 따라야 하는 제네릭 추상 인터페이스."""

    @abstractmethod
    def push(self, item: T) -> None:
        """스택 맨 위에 새 요소를 추가한다."""

    @abstractmethod
    def pop(self) -> T:
        """스택 맨 위 요소를 제거하고 반환한다. 비어 있으면 예외를 발생시켜야 한다."""

    @abstractmethod
    def peek(self) -> T:
        """스택 맨 위 요소를 제거하지 않고 반환한다. 비어 있으면 예외를 발생시켜야 한다."""

    @abstractmethod
    def is_empty(self) -> bool:
        """스택이 비어 있으면 True, 아니면 False를 반환한다."""

    @abstractmethod
    def size(self) -> int:
        """스택에 저장된 요소의 개수를 반환한다."""
