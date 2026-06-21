"""
RecurringTask 클래스와 utils의 파일 입출력 기능을 테스트하는 모듈입니다.
"""

import os
from todo_manager.subclass import RecurringTask
from todo_manager.utils import save_tasks_to_json, load_tasks_from_json

def test_recurring_task_cycle_success():
    """[정상 5] 반복 할 일의 주기가 올바를 때 요약본에 [유효]가 뜨는지 테스트합니다."""
    rec_task = RecurringTask("매주 보고서 쓰기", 2, "2026-12-31", "매주")
    assert "[유효]" in rec_task.get_summary()
    assert "반복 주기: 매주" in rec_task.get_summary()

def test_recurring_task_invalid_cycle_edge_case():
    """[엣지 2] 반복 주기에 잘못된 값이 들어왔을 때 [오류] 표시가 뜨는지 테스트합니다."""
    rec_task = RecurringTask("가끔 하는 일", 3, "2026-12-31", "가끔")
    assert "[오류: 잘못된 주기]" in rec_task.get_summary()

def test_json_save_and_load_success():
    """[정상 6] 할 일 목록이 JSON 파일로 잘 저장되고 불러와지는지 테스트합니다."""
    test_file = "test_tasks.json"
    tasks = [
        RecurringTask("테스트 할 일", 1, "2026-12-31", "매일")
    ]
    
    try:
        save_tasks_to_json(tasks, test_file)
        loaded = load_tasks_from_json(test_file)
        
        assert len(loaded) == 1
        assert loaded[0]["title"] == "테스트 할 일"
        assert loaded[0]["cycle"] == "매일"
    finally:
        # 테스트가 끝나면 생성된 임시 파일을 삭제하여 깔끔하게 유지합니다.
        if os.path.exists(test_file):
            os.remove(test_file)

def test_json_load_file_not_found_edge_case():
    """[엣지 3] 존재하지 않는 파일명을 불러왔을 때 에러 대신 빈 리스트를 주는지 테스트합니다."""
    loaded = load_tasks_from_json("does_not_exist.json")
    assert loaded == []