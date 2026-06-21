"""
Task 클래스의 핵심 기능과 기한 마감 로직을 테스트하는 모듈입니다.
"""

from todo_manager.core import Task

def test_task_creation_success():
    """[정상 1] 일반 할 일이 정상적으로 생성되는지 테스트합니다."""
    task = Task("파이썬 과제하기", 1, "2026-12-31")
    assert task.title == "파이썬 과제하기"
    assert task.priority == 1
    assert task.due_date == "2026-12-31"
    assert task.completed is False

def test_task_complete_success():
    """[정상 2] 할 일을 완료 상태로 변경하는 기능이 잘 작동하는지 테스트합니다."""
    task = Task("운동하기", 2, "2026-12-31")
    task.complete()
    assert task.completed is True
    assert "[완료]" in task.get_summary()

def test_task_summary_in_progress():
    """[정상 3] 마감 기한이 남은 할 일의 요약본이 [진행중]으로 나오는지 테스트합니다."""
    task = Task("독서하기", 3, "2026-12-31")
    assert "[진행중]" in task.get_summary()

def test_task_summary_overdue():
    """[정상 4] 마감 기한이 지난 할 일의 요약본이 [기한마감]으로 나오는지 테스트합니다."""
    # 2026년 기준 이미 지난 날짜 입력
    task = Task("과거의 할 일", 1, "2026-01-01")
    assert "[기한마감]" in task.get_summary()

def test_task_invalid_date_format_edge_case():
    """[엣지 1] 날짜 형식이 잘못 들어왔을 때 프로그램이 터지지 않고 정상 처리되는지 테스트합니다."""
    task = Task("날짜 오류 할 일", 1, "2026년 12월 31일")
    # 예외가 터지지 않고 [진행중] 문자열이 안전하게 출력되어야 함
    assert "[진행중]" in task.get_summary()