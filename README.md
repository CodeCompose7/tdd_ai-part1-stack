# TDD AI Stack Examples

파이썬 제네릭 스택 인터페이스와 두 가지 구현(`ListStack`, `DequeStack`)을 포함한 예제 프로젝트입니다. 계약 테스트 패턴으로 각 구현을 검증합니다.

## 구성
- `stack/stack.py`: 추상 스택 인터페이스 (`push`, `pop`, `peek`, `is_empty`, `size`).
- `stack/list_stack.py`: `list` 기반 스택 구현.
- `stack/deque_stack.py`: `collections.deque` 기반 스택 구현.
- `tests/test_stack_interface.py`: `StackContract` 계약 테스트 베이스 (pytest, fixture `stack_fixture`).
- `tests/test_list_stack.py`, `tests/test_deque_stack.py`: 각 구현을 계약 테스트에 연결.

## 설치
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 테스트 실행
```bash
pytest -v
# 특정 구현만
pytest tests/test_list_stack.py -v
pytest tests/test_deque_stack.py -v
```

## 사용 예시
```python
from stack import ListStack

s = ListStack[int]()
s.push(1)
s.push(2)
top = s.peek()   # 2
s.pop()          # 2
```

