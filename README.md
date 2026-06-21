# Todo Manager Package
소프트웨어 공학 원칙을 적용한 할 일 관리 패키지입니다.

# 1. 프로젝트 개요
사용자가 할 일과 반복되는 할 일을 관리하고 저장하고 사용자에게 알려주는 프로젝트임.

# 2.설치 방법
본 패키지는 표준 `setuptools` 기반으로 작성되어, 가상환경이 활성화된 상태에서 프로젝트 루트 디렉토리(setup.py가 있는 위치)로 이동한 뒤 아래 명령어를 실행하면 로컬 환경에 즉시 설치됩니다.

현재 폴더(.)에 있는 패키지를 설치
```bash
pip install .
3.빠른 시작 코드 예시
from todo_manager import Task, RecurringTask
from todo_manager.utils import save_tasks_to_json

# # 1. 일반 할 일 및 반복 할 일 객체 생성
task = Task("소프트웨어 공학 과제 제출", 1, "2026-06-20")
sub_task = RecurringTask("매주 백업하기", 2, "2026-12-31", "매주")

# # 2. 결과 출력 (실시간 기한 마감 및 유효성 검증 확인)
print(task.get_summary())     # 출력: [기한마감] 소프트웨어 공학 과제 제출 ...
print(sub_task.get_summary()) # 출력: [진행중] 매주 백업하기 ...
4.주요 기능 설명
할 일의 제목
우선순위 (1: 높음, 2: 보통, 3: 낮음)
마감 기한
완료시 완료 표시
미 완료시 진행중 표시
마감 기한 초과시 기한마감 표시
5.테스트 실행 방법
1) 테스트 필수 라이브러리 설치
테스트를 실행하기 전, 가상환경이 활성화된 상태에서 의존성 라이브러리를 먼저 설치해야 합니다.
pip install -r requirements.txt
그 다음 터미널에 pytest 입력
6.작성자 정보
202620892 컴퓨터 공학과 전민기
pycodestyle 실행 결과 캡처
![alt text](image/python_capture_2.JPG) <--pycodestyle 실행 결과 캡처
![alt text](image/python_capture_1.JPG) <--테스트 실행 결과 캡처