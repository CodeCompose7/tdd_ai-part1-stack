"""Stack 인터페이스 계약(Contract) 테스트 베이스."""

from __future__ import annotations

import abc
import pytest

from stack import Stack


class StackContract(abc.ABC):
    """각 스택 구현이 상속해 재사용할 계약 테스트."""

    __test__ = False  # 베이스 자체는 테스트 수집 대상에서 제외

    @pytest.fixture()
    @abc.abstractmethod
    def stack_fixture(self) -> Stack[int]:
        """테스트 대상 스택 구현을 반환해야 한다."""
        raise NotImplementedError

    def test_basic_push_pop_peek(self, stack_fixture: Stack[int]) -> None:
        """기본적인 push, pop, peek 동작을 검증."""
        stack_fixture.push(1)
        stack_fixture.push(2)
        assert stack_fixture.peek() == 2
        assert stack_fixture.pop() == 2
        assert stack_fixture.pop() == 1
        assert stack_fixture.is_empty()
        assert stack_fixture.size() == 0

    def test_pop_on_empty_raises(self, stack_fixture: Stack[int]) -> None:
        """비어 있는 스택에서 pop 시 예외 발생을 검증."""
        with pytest.raises(IndexError):
            stack_fixture.pop()

    def test_peek_on_empty_raises(self, stack_fixture: Stack[int]) -> None:
        """비어 있는 스택에서 peek 시 예외 발생을 검증."""
        with pytest.raises(IndexError):
            stack_fixture.peek()

    def test_multiple_operations_order(self, stack_fixture: Stack[int]) -> None:
        """여러 동작 조합에서 순서/크기 유지 여부를 검증."""
        stack_fixture.push(1)
        stack_fixture.push(2)
        stack_fixture.push(3)
        assert stack_fixture.size() == 3
        assert stack_fixture.peek() == 3
        assert stack_fixture.pop() == 3
        stack_fixture.push(4)
        assert stack_fixture.peek() == 4
        assert stack_fixture.pop() == 4
        assert stack_fixture.pop() == 2
        assert stack_fixture.pop() == 1
        assert stack_fixture.is_empty()
