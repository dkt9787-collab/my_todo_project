"""
할 일 관리 패키지의 핵심(core) 모델을 정의하는 모듈입니다.
"""

from datetime import datetime


class Task:
    """
    단일 할 일(Task)을 나타내는 부모 클래스입니다.
    """

    def __init__(self, title: str, priority: int, due_date: str):
        """
        Task 객체를 초기화합니다.

        :param title: 할 일의 제목
        :param priority: 우선순위 (1: 높음, 2: 보통, 3: 낮음)
        :param due_date: 마감 기한 (형식: 'YYYY-MM-DD', 예: '2026-06-20')
        """
        self.title = title
        self.priority = priority
        self.due_date = due_date
        self.completed = False

    def complete(self) -> None:
        """
        현재 할 일을 완료 상태로 변경합니다.
        """
        self.completed = True

    def _is_overdue(self) -> bool:
        """
        비공개(non-public) 메서드: 현재 날짜 기준으로 마감 기한이 지났는지 확인합니다.
        """
        try:
            due = datetime.strptime(self.due_date, "%Y-%m-%d").date()
            return not self.completed and datetime.today().date() > due
        except ValueError:
            return False

    def get_summary(self) -> str:
        """
        할 일의 요약 정보를 문자열로 반환합니다.

        교수님 요구사항: doctest 검증 가능한 사용 예시 포함 (>>> 형태)
        >>> task = Task("테스트 과제", 1, "2026-12-31")
        >>> task.get_summary()
        '[진행중] 테스트 과제 (우선순위: 1, 기한: 2026-12-31)'

        :return: 할 일 요약 문자열
        """
        if self.completed:
            status = "[완료]"
        elif self._is_overdue():
            status = "[기한마감]"
        else:
            status = "[진행중]"

        return (
            f"{status} {self.title} "
            f"(우선순위: {self.priority}, 기한: {self.due_date})"
        )