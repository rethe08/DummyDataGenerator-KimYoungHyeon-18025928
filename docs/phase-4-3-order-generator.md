# phase-4-3-order-generator.md - OrderGenerator 구현

## 목표
`OrderGenerator`를 구현하고 단위 테스트로 검증한다.
파일 I/O 없이 순수하게 Order 더미 데이터 dict 리스트를 생성하는 역할만 담당한다.

---

## 설계 결정 사항

- **order_id 순번 전략**: `generate(count, sample_ids)` 호출 시 **항상 0001부터 시작**한다.
  동일 날짜에 재호출하면 같은 order_id가 생성될 수 있으나, 중복 방지 책임은 JsonWriter에 있으며
  Generator는 순수 생성만 담당한다. (SampleGenerator와 동일한 설계 원칙)

---

## 구현 항목

### `generator/order_generator.py`

```python
# OrderGenerator 클래스
#
# 고객명 풀 (CUSTOMER_POOL) - 6개:
#   "삼성전자 파운드리", "SK하이닉스", "LG이노텍",
#   "DB하이텍", "네패스", "동부하이텍"
#
# 허용 상태 풀 (STATUS_POOL) - 4개:
#   "RESERVED", "PRODUCING", "CONFIRMED", "RELEASE"
#   (REJECTED는 더미 데이터 생성 대상에서 제외)
#
# 메서드:
#   generate(count: int, sample_ids: list[str]) -> list[dict]
#     - count 개수만큼 Order dict 생성하여 반환
#     - order_id: f"ORD-{오늘날짜YYYYMMDD}-{순번:04d}" (예: ORD-20260508-0001)
#     - sample_id: sample_ids 풀에서 random.choice()
#     - customer_name: CUSTOMER_POOL에서 random.choice()
#     - quantity: 10 ~ 500 범위 random 정수
#     - status: STATUS_POOL에서 random.choice()
#     - sample_ids가 빈 리스트이면 ValueError 발생
#
# 반환 dict 형식 (Phase 2 JSON 포맷과 동일):
#   {
#     "order_id": "ORD-20260508-0001",
#     "sample_id": "S-001",
#     "customer_name": "삼성전자 파운드리",
#     "quantity": 100,
#     "status": "RESERVED"
#   }
#
# 제약:
#   - 파일 I/O 금지
#   - config 모듈 import 금지
```

---

## 의존 관계
- 표준 라이브러리(`random`, `datetime`) 만 사용
- `repository` 및 `config` import 금지

---

## 단위 테스트 (`tests/test_order_generator.py`)

| 테스트명 | 검증 내용 |
|---------|----------|
| `test_generate_correct_count` | `generate(10, ids)` → 반환 리스트 길이 10 |
| `test_generate_unique_ids` | 생성된 모든 `order_id` 값이 중복 없음 |
| `test_generate_valid_status` | 모든 `status`가 STATUS_POOL 4개 값 중 하나 |
| `test_generate_sample_id_from_pool` | 모든 `sample_id`가 전달된 `sample_ids` 풀 내에 있음 |
| `test_generate_valid_quantity` | 모든 `quantity`: 10 이상 500 이하 정수 |
| `test_generate_empty_sample_ids_raises` | `sample_ids=[]` → ValueError 발생 |

---

## 체크리스트

- [x] `generator/order_generator.py` OrderGenerator 클래스 구현
- [x] `CUSTOMER_POOL` 6개 고객명 정의
- [x] `STATUS_POOL` 4개 상태 정의 (REJECTED 제외)
- [x] `generate(count, sample_ids)` 구현
- [x] 빈 `sample_ids` 예외 처리 구현 (ValueError)
- [x] `tests/test_order_generator.py` 단위 테스트 6개 작성
- [x] `pytest` 실행 시 6개 전체 PASS
- [x] generator 내부에서 파일 I/O 없음 확인
