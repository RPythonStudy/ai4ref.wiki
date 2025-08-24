
# Logging Reference

이 문서는 R과 Python 프로젝트에서 일관된 로깅을 구현하기 위한 실무 가이드입니다.
스크립트 작성 시 아래 내용을 참고하여 로깅 코드를 제안하세요.

---

## 1. 로깅 아키텍처

- Python: `src/common/logger.py`
- R: `src/common/logger.R`
- 모든 로그는 콘솔(`stdout`)과 파일(`logs/dev.log`)에 출력
- 콘솔: `[timestamp] [level] [logger name] message`
- 파일: JSON 형식 로그 (ELK Stack 등 연동 가능)

---

## 2. 로그 레벨

| Level      | 설명                       | 예시                      |
|------------|----------------------------|---------------------------|
| CRITICAL   | 시스템 중단, 치명적 오류    | DB 연결 실패              |
| ERROR      | 오류 발생, 시스템 계속 동작 | 파일 처리 실패            |
| WARNING    | 주의 필요                  | 권한 부족, 설정 누락      |
| INFO       | 일반 정보                  | 작업 시작/완료            |
| DEBUG      | 상세 정보, 디버깅          | 변수 값, 함수 호출 흐름   |

---

## 3. Python 로깅 사용법

### 기본 로거
```python
from common.logger import get_logger
logger = get_logger()  # 기본 프로젝트명
logger = get_logger("custom_name")  # 커스텀 이름
```

### 래퍼 함수 (권장)
```python
from common.logger import log_debug, log_info, log_warn, log_error, log_critical

log_debug("디버그 메시지")
log_info("정보 메시지")
log_warn("경고 메시지")
log_error("에러 메시지")
log_critical("심각한 오류")
```

### 감사 로그
```python
from common.logger import audit_log

audit_log(
    action="파일_처리_완료",
    detail={"파일명": "data.csv", "처리건수": 1000},
    compliance="개인정보보호법 제28조"
)
```

---

## 4. R 로깅 사용법

### 초기화
```r
# src/R/logger.R 포함
invisible(lapply(
  list.files(here::here("src", "R"), pattern = "\\.R$", full.names = TRUE),
  source,
  encoding = "UTF-8"
))
init_logger()  # .env의 LOG_LEVEL 자동 적용
```

### 로그 출력
```r
log_debug("디버그 메시지")
log_info("정보 메시지")
log_warn("경고 메시지")
log_error("오류 메시지")
```
출력 예시: `[2025-08-02 11:09:49] [DEBUG] 디버그 메시지`

---

## 5. 환경설정

### .env 예시
```env
PYTHONPATH=/home/ben/projects/project_name
LOG_LEVEL=DEBUG
PROJECT_NAME=project_name
LOG_PATH=logs/dev.log
```
- R과 Python 모두 `LOG_LEVEL`을 사용
- R은 `.env`에서 자동으로 읽음

---

## 6. Quarto(QMD)에서의 사용 예시

```markdown
```{r}
#| label: setup
#| include: false
invisible(lapply(
  list.files(here::here("src", "R"), pattern = "\\.R$", full.names = TRUE),
  source,
  encoding = "UTF-8"
))
init_logger()
```

```{python}
from common.logger import log_info
log_info("Python 코드 블록 실행")
```
```

---

## 7. 체크리스트

- Python: `from common.logger import log_debug, log_info, log_warn, log_error` 사용
- R: `init_logger()` 후 `log_info()`, `log_debug()` 등 사용
- .env 파일로 환경 변수 관리
- Quarto 문서에서는 필요시만 로깅 적용

---

## 8. 주의사항

- PYTHONPATH는 `direnv`와 `.envrc`로 자동 설정됨
- Python에서 `sys.path.append` 등 수동 경로 추가는 불필요
- VS Code에서는 `.env`와 `direnv` 설정을 통해 환경 자동 적용

---

이 문서를 기반으로 R/Python 스크립트에 로깅 코드를 제안하세요.
실제 함수명, 예시, 환경설정 등은 반드시 본 문서의 내용을 따르도록 합니다.