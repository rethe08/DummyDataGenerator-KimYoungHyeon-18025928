# phase-4-4-json-writer.md - JsonWriter 구현

## 목표
`JsonWriter`를 구현하고 단위 테스트로 검증한다.
JSON 파일 읽기·쓰기만 담당하며, 데이터 생성 로직은 포함하지 않는다.

---

## 구현 항목

### `repository/json_writer.py`

```python
# JsonWriter 클래스
#
# 생성자:
#   __init__(samples_file: str, orders_file: str)
#     - JSON 파일 경로를 인수로 수신하여 저장
#
# 메서드:
#   append_samples(samples: list[dict]) -> int
#     - 기존 samples_file 읽기 (파일 없으면 빈 dict로 시작)
#     - 각 sample의 "id" 키로 중복 여부 판단
#     - 중복 ID는 스킵, 비중복 항목만 추가
#     - 변경된 전체 dict를 samples_file에 저장 (indent=2)
#     - 실제로 추가된 건수(int) 반환
#
#   append_orders(orders: list[dict]) -> int
#     - 기존 orders_file 읽기 (파일 없으면 빈 dict로 시작)
#     - 각 order의 "order_id" 키로 중복 여부 판단
#     - 중복 ID는 스킵, 비중복 항목만 추가
#     - 변경된 전체 dict를 orders_file에 저장 (indent=2)
#     - 실제로 추가된 건수(int) 반환
#
#   read_sample_ids() -> list[str]
#     - 현재 samples_file을 읽어 저장된 모든 id 값을 리스트로 반환
#     - 파일이 없거나 비어 있으면 빈 리스트([]) 반환
#     - main.py가 Order 생성 전 sample_id 풀을 확보하기 위해 사용
#
#   clear_all() -> None
#     - samples_file, orders_file 모두 빈 dict({})로 덮어쓰기
#
# JSON 저장 형식 (Phase 2 호환):
#   samples.json : { "S-001": { ...sample dict... }, ... }
#   orders.json  : { "ORD-...": { ...order dict... }, ... }
#
# 제약:
#   - generator 모듈 import 금지
#   - 데이터 생성 로직 포함 금지
```

---

## 의존 관계
- 표준 라이브러리(`json`, `os`) 만 사용
- `generator` import 금지

---

## 단위 테스트 (`tests/test_json_writer.py`)

| 테스트명 | 검증 내용 |
|---------|----------|
| `test_append_samples_new_file` | 파일 없을 때 samples 추가 → 반환값 = 추가 건수 |
| `test_append_samples_skip_duplicate` | 중복 id 포함 목록 전달 → 반환값 = 비중복 건수만 |
| `test_append_orders_new_file` | 파일 없을 때 orders 추가 → 반환값 = 추가 건수 |
| `test_append_orders_skip_duplicate` | 중복 order_id 포함 목록 전달 → 반환값 = 비중복 건수만 |
| `test_clear_all_resets_both_files` | `clear_all()` 후 두 파일 모두 `{}` |
| `test_read_sample_ids_returns_ids` | samples 추가 후 `read_sample_ids()` → id 리스트 반환 |
| `test_read_sample_ids_empty_when_no_file` | 파일 없을 때 `read_sample_ids()` → 빈 리스트 반환 |

> 테스트는 pytest의 `tmp_path` fixture를 사용하여 임시 디렉토리에 파일을 생성한다.

---

## 체크리스트

- [x] `repository/json_writer.py` JsonWriter 클래스 구현
- [x] `append_samples()` 구현 (파일 없음 처리 + 중복 ID 스킵 + 반환값)
- [x] `append_orders()` 구현 (파일 없음 처리 + 중복 ID 스킵 + 반환값)
- [x] `read_sample_ids()` 구현 (파일 없음 → 빈 리스트)
- [x] `clear_all()` 구현
- [x] `tests/test_json_writer.py` 단위 테스트 7개 작성
- [x] `pytest` 실행 시 7개 전체 PASS
- [x] JsonWriter 내부에서 데이터 생성 로직 없음 확인
