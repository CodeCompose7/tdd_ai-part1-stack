"""ListStack 구현을 계약 테스트에 연결."""

import pytest

from stack import ListStack
from tests.test_stack_interface import StackContract


class TestListStack(StackContract):
    """StackContract를 ListStack에 적용."""

    __test__ = True  # 계약 테스트 실행

    @pytest.fixture()
    def stack_fixture(self) -> ListStack[int]:
        return ListStack()
