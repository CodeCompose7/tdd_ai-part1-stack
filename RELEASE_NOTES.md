# RELEASE NOTES

## v0.2
- Stack 인터페이스 (`stack/stack.py`)에 제네릭 추상 메서드 정의: `push`, `pop`, `peek`, `is_empty`, `size`.
- 구현 추가:
  - `ListStack`: 내부 `list` 기반 스택.
  - `DequeStack`: `collections.deque` 기반 스택.
- 계약 테스트(Contract Tests):
  - `StackContract`(`tests/test_stack_interface.py`): pytest fixture `stack_fixture`로 구현 주입.
  - `TestListStack`, `TestDequeStack`에서 `StackContract` 상속 후 `stack_fixture`로 각 구현 반환.
- 공개 API 확장: `stack/__init__.py`에서 `Stack`, `ListStack`, `DequeStack` export.

## v0.1
- 초기 베이스 셋업:
  - `.devcontainer/devcontainer.json`
  - `.gitignore`
  - `Pyproject.toml`
  - `requirements.txt`

