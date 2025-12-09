"""DequeStack 구현을 계약 테스트에 연결."""

import pytest

from stack import DequeStack
from tests.test_stack_interface import StackContract


class TestDequeStack(StackContract):
    """StackContract를 DequeStack에 적용."""

    __test__ = True  # 계약 테스트 실행

    @pytest.fixture()
    def stack_fixture(self) -> DequeStack[int]:
        return DequeStack()
