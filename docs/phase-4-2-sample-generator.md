# phase-4-2-sample-generator.md - SampleGenerator 구현

## 목표
`SampleGenerator`를 구현하고 단위 테스트로 검증한다.
파일 I/O 없이 순수하게 Sample 더미 데이터 dict 리스트를 생성하는 역할만 담당한다.

---

## 설계 결정 사항

- **yield_rate 범위 (0.70 ~ 0.99)**: PRD는 유효 범위를 0.0 ~ 1.0으로 정의하나,
  더미 데이터 생성 도구의 목적은 현실적인 테스트 시나리오 재현이다.
  실제 반도체 공정에서 수율 0.7 미만은 공정 이상 상태에 해당하므로
  테스트 데이터로서 의미 없는 극단값(0.0 ~ 0.69)은 의도적으로 제외한다.
  PRD 위반이 아닌, PRD 허용 범위 내의 의도적 축소이다.

- **id 순번 전략**: `generate(count)` 호출 시 **항상 S-001부터 시작**한다.
  동일한 id로 재생성되는 경우 JsonWriter의 중복 ID 스킵 기능이 이를 처리한다.
  (의도된 설계: 중복 방지 책임은 JsonWriter에 있으며, Generator는 순수 생성만 담당)

---

## 구현 항목

### `generator/sample_generator.py`

```python
# SampleGenerator 클래스
#
# 시료명 풀 (NAME_POOL) - 6개:
#   "실리콘 웨이퍼-8인치", "GaN 에피택셜-4인치", "SiC 파워기판-6인치",
#   "포토레지스트-PR7", "산화막 웨이퍼-SiO2", "질화막 웨이퍼-Si3N4"
#
# 메서드:
#   generate(count: int) -> list[dict]
#     - count 개수만큼 Sample dict 생성하여 반환
#     - id: f"S-{순번:03d}" (호출 시마다 항상 1부터 시작, 예: S-001, S-002)
#       ※ 중복 ID 처리는 JsonWriter의 책임이며, Generator는 순수 생성만 담당
#     - name: NAME_POOL에서 순환(cycle) 선택
#     - avg_production_time: 0.1 ~ 2.0 범위 random, round(..., 1)
#     - yield_rate: 0.70 ~ 0.99 범위 random, round(..., 2)
#       ※ PRD 허용 범위(0.0~1.0) 내의 의도적 축소 — 현실적 더미 데이터 목적
#     - stock: 0 ~ 500 범위 random 정수
#
# 반환 dict 형식 (Phase 2 JSON 포맷과 동일):
#   {
#     "id": "S-001",
#     "name": "실리콘 웨이퍼-8인치",
#     "avg_production_time": 1.5,
#     "yield_rate": 0.90,
#     "stock": 150
#   }
#
# 제약:
#   - 파일 I/O 금지 (파일 읽기·쓰기 없음)
#   - config 모듈 import 금지
```

---

## 의존 관계
- 표준 라이브러리(`random`, `itertools`) 만 사용
- `repository` 및 `config` import 금지

---

## 단위 테스트 (`tests/test_sample_generator.py`)

| 테스트명 | 검증 내용 |
|---------|----------|
| `test_generate_correct_count` | `generate(5)` → 반환 리스트 길이 5 |
| `test_generate_unique_ids` | 생성된 모든 id 값이 중복 없음 |
| `test_generate_valid_yield_rate` | 모든 `yield_rate`: 0.70 이상 0.99 이하 |
| `test_generate_valid_avg_time` | 모든 `avg_production_time`: 0.1 이상 2.0 이하 |
| `test_generate_valid_stock` | 모든 `stock`: 0 이상 500 이하 정수 |
| `test_generate_required_keys` | 반환 dict에 5개 필수 키 모두 포함 확인 |

---

## 체크리스트

- [x] `generator/sample_generator.py` SampleGenerator 클래스 구현
- [x] `NAME_POOL` 6개 시료명 정의
- [x] `generate(count)` 구현 (id 순번, 랜덤 속성, 순환 이름 선택)
- [x] `tests/test_sample_generator.py` 단위 테스트 6개 작성
- [x] `pytest` 실행 시 6개 전체 PASS
- [x] generator 내부에서 파일 I/O 없음 확인
