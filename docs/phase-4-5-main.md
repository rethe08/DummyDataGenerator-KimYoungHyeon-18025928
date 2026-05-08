# phase-4-5-main.md - main.py 통합

## 목표
SampleGenerator, OrderGenerator, JsonWriter를 연결하는 `main.py`를 구현하여
더미 데이터 생성 도구 전체 흐름이 동작하는 콘솔 앱을 완성한다.

---

## 구현 항목

### `main.py`

```python
# 진입점 및 메뉴 루프
#
# 흐름:
#   1. config에서 파일 경로 및 기본값 로드
#   2. SampleGenerator, OrderGenerator, JsonWriter 인스턴스 생성
#   3. 메뉴 루프 시작 → 선택에 따라 해당 동작 실행
#
# 메뉴 동작:
#   [1] Sample 더미 생성
#       - 개수 입력 (빈 입력 시 DEFAULT_SAMPLE_COUNT 사용)
#       - SampleGenerator.generate(count) → JsonWriter.append_samples()
#       - f"{추가된_건수}개의 Sample이 추가되었습니다." 출력
#
#   [2] Order 더미 생성
#       - 개수 입력 (빈 입력 시 DEFAULT_ORDER_COUNT 사용)
#       - 기존 samples.json에서 sample_id 목록 로드: JsonWriter.read_sample_ids() 사용
#       - sample_id 목록이 비어있으면 "먼저 Sample을 생성하세요." 출력 후 메뉴로 복귀
#       - OrderGenerator.generate(count, sample_ids) → JsonWriter.append_orders()
#       - f"{추가된_건수}개의 Order가 추가되었습니다." 출력
#
#   [3] Sample + Order 한번에 생성
#       - Sample 개수, Order 개수 각각 입력
#       - [1] 처리 후 [2] 처리 순서대로 실행
#       - 각 추가 건수 출력
#
#   [C] 전체 데이터 초기화
#       - "정말 초기화하시겠습니까? (y/N) " 확인
#       - 'y' 또는 'Y' 입력 시 JsonWriter.clear_all() 실행 → "초기화되었습니다." 출력
#       - 그 외 입력 시 취소
#
#   [0] 종료
#       - "종료합니다." 출력 후 루프 탈출
#
#   그 외
#       - "잘못된 입력입니다." 출력 후 메뉴 재출력
```

---

## 레이어 연결 최종 확인

| 레이어 | 허용 | 금지 |
|--------|------|------|
| generator/ | 순수 dict 생성 | 파일 I/O |
| repository/ | 파일 읽기·쓰기 | 데이터 생성 로직 |
| config.py | 경로/기본값 상수 | 비즈니스 로직 |
| main.py | 레이어 연결 + 메뉴 | 직접 파일 I/O, 직접 데이터 생성 |

---

## 통합 확인 시나리오 (수동 실행 체크리스트)

> main.py는 표준입력을 사용하므로 자동화 테스트 대상이 아님.
> 아래 시나리오를 수동 실행으로 확인하고 체크리스트를 [x]로 표시한다.

1. 앱 실행 → 메뉴 항목 출력 확인
2. `[1]` 선택 → 빈 입력(기본값 5개) → Sample 5개 추가 메시지 확인
3. `[1]` 재선택 → 동일 ID 중복 스킵 → 추가 건수 0 확인
4. `[2]` 선택 → Order 생성 → 추가 건수 출력 확인
5. `[C]` 선택 후 'y' → 초기화 확인 → data 파일 `{}` 리셋 확인
6. `[2]` 선택 (Sample 없는 상태) → "먼저 Sample을 생성하세요." 출력 확인
7. `[3]` 선택 → Sample+Order 동시 생성 → 각 추가 건수 출력 확인
8. `[C]` 선택 후 'N' → 취소 메시지 확인
9. `[0]` 선택 → 종료 메시지 후 종료 확인
10. 잘못된 입력 → "잘못된 입력입니다." 출력 후 메뉴 재출력 확인

---

## 체크리스트

- [x] `main.py` 구현 (메뉴 루프 + 레이어 연결)
- [x] 메뉴 [1] Sample 생성 동작 확인 (기본값 처리 포함)
- [x] 메뉴 [1] 중복 스킵 시 추가 건수 0 출력 확인
- [x] 메뉴 [2] Order 생성 동작 확인
- [x] 메뉴 [2] Sample 없는 상태 안내 메시지 확인
- [x] 메뉴 [3] 동시 생성 동작 확인
- [x] 메뉴 [C] 초기화 확인 프롬프트 + 동작 확인
- [x] 메뉴 [C] 취소 동작 확인
- [x] 메뉴 [0] 종료 동작 확인
- [x] 잘못된 입력 처리 확인
- [x] 전체 단위 테스트 (6 + 6 + 7 = 19개) PASS 확인
