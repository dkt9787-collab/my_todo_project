"""
할 일 데이터 파일 저장 및 로드를 처리하는 모듈입니다.
"""

import json


def save_tasks_to_json(tasks: list, file_path: str) -> None:
    """
    할 일 객체 리스트를 JSON 파일로 저장합니다. (DRY 원칙 준수)

    :param tasks: Task 또는 RecurringTask 객체들이 담긴 리스트
    :param file_path: 저장할 파일 경로
    """
    serialized_tasks = []
    for task in tasks:
        task_data = {
            "title": task.title,
            "priority": task.priority,
            "due_date": task.due_date,
            "completed": task.completed,
            "cycle": getattr(task, "cycle", None)
        }
        serialized_tasks.append(task_data)

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(serialized_tasks, f, ensure_ascii=False, indent=4)


def load_tasks_from_json(file_path: str) -> list:
    """
    JSON 파일로부터 할 일 데이터를 읽어와 딕셔너리 리스트로 반환합니다.

    :param file_path: 읽어올 파일 경로
    :return: 파일에서 읽은 할 일 데이터 리스트
    """
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []