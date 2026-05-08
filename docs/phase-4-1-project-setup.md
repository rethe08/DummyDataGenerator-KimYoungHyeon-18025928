# phase-4-1-project-setup.md - 프로젝트 초기 구조 설정

## 목표
패키지 폴더 구조와 프로젝트 기반 파일을 생성한다.
코드 구현은 하지 않으며, 구조와 설정 파일만 완성한다.

---

## 구현 항목

### 생성할 파일 및 폴더

```
4_DummyDataGenerator-yhyeon08.kim-18025928/
├── generator/
│   └── __init__.py          # 빈 파일
├── repository/
│   └── __init__.py          # 빈 파일
├── tests/
│   └── __init__.py          # 빈 파일
├── data/
│   ├── samples.json         # 초기값: {}
│   └── orders.json          # 초기값: {}
├── config.py
├── requirements.txt
└── .gitignore
```

### `config.py`

```python
import os

# 실행 위치에 무관하게 config.py 기준 절대경로 사용
_BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(_BASE_DIR, "data")
SAMPLES_FILE = os.path.join(DATA_DIR, "samples.json")
ORDERS_FILE = os.path.join(DATA_DIR, "orders.json")
DEFAULT_SAMPLE_COUNT = 5
DEFAULT_ORDER_COUNT = 10
```

### `requirements.txt`

```
pytest==8.3.5
```

### `.gitignore`

```
__pycache__/
*.pyc
*.pyo
.pytest_cache/
*.egg-info/
dist/
build/
.venv/
venv/
```

---

## 체크리스트

- [x] generator/ 폴더 및 `__init__.py` 생성
- [x] repository/ 폴더 및 `__init__.py` 생성
- [x] tests/ 폴더 및 `__init__.py` 생성
- [x] data/ 폴더 생성 및 `samples.json`, `orders.json` 초기화 (`{}`)
- [x] `config.py` 작성 (5개 설정값)
- [x] `requirements.txt` 작성
- [x] `.gitignore` 작성
- [x] `pytest` 설치 및 실행 확인 (테스트 없음 상태에서 오류 없이 종료)
