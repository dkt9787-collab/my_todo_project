"""
반복되는 할 일과 같은 특수 할 일 클래스들을 정의하는 모듈입니다.
"""

from todo_manager.core import Task


class RecurringTask(Task):
    """
    매주 또는 매달 반복되는 할 일을 나타내는 자식 클래스입니다.
    부모 클래스를 상속받습니다.
    """

    def __init__(self, title: str, priority: int, due_date: str, cycle: str):
        """
        RecurringTask 객체를 초기화합니다.
        """
        super().__init__(title, priority, due_date)
        
        self.cycle = cycle

    def _validate_cycle(self) -> bool:
        """
        비공개 메서드: 주기가 올바르게 설정되었는지 검증합니다.
        """
        allowed_cycles = ["매일", "매주", "매달"]
        return self.cycle in allowed_cycles

    def get_summary(self) -> str:
        """
        부모 클래스의 get_summary 메서드를 재정의 하여 
        반복 주기 정보를 추가합니다. 부모의 기한마감 로직이 그대로 반영됩니다.

        :return: 반복 할 일 요약 문자열
        """
        base_summary = super().get_summary()
        valid_marker = (
            "[유효]" if self._validate_cycle() else "[오류: 잘못된 주기]"
        )
        return f"{base_summary} - 반복 주기: {self.cycle} {valid_marker}"