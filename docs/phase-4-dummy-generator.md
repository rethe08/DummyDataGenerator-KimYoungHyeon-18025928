# phase-4-dummy-generator.md - Dummy 데이터 생성 Tool (개요)

## 개요
- 목적: 테스트용 더미 데이터(Sample, Order)를 생성하여 JSON DB에 추가하는 독립 개발자 도구
- 폴더: `4_DummyDataGenerator-yhyeon08.kim-18025928/`
- JSON 포맷: Phase 2 (DataPersistence)와 동일한 형식 사용
- 기존 데이터에 추가(append) 방식으로 동작

---

## Sub-Phase 목록

| Sub-Phase | 이름 | 세부 문서 | 상태 |
|-----------|------|-----------|------|
| 4-1 | 프로젝트 초기 구조 설정 | phase-4-1-project-setup.md | 완료 |
| 4-2 | SampleGenerator 구현 | phase-4-2-sample-generator.md | 완료 |
| 4-3 | OrderGenerator 구현 | phase-4-3-order-generator.md | 완료 |
| 4-4 | JsonWriter 구현 | phase-4-4-json-writer.md | 완료 |
| 4-5 | main.py 통합 | phase-4-5-main.md | 완료 |

---

## 최종 디렉토리 구조 (전체 완성 시)

```
4_DummyDataGenerator-yhyeon08.kim-18025928/
├── generator/
│   ├── __init__.py
│   ├── sample_generator.py
│   └── order_generator.py
├── repository/
│   ├── __init__.py
│   └── json_writer.py
├── data/
│   ├── samples.json
│   └── orders.json
├── config.py
├── main.py
├── tests/
│   ├── __init__.py
│   ├── test_sample_generator.py
│   ├── test_order_generator.py
│   └── test_json_writer.py
├── docs/
│   ├── phase-4-dummy-generator.md  (본 파일)
│   ├── phase-4-1-project-setup.md
│   ├── phase-4-2-sample-generator.md
│   ├── phase-4-3-order-generator.md
│   ├── phase-4-4-json-writer.md
│   └── phase-4-5-main.md
├── requirements.txt
└── .gitignore
```

---

## JSON 데이터 포맷 (Phase 2 호환)

### samples.json
```json
{
  "S-001": {
    "id": "S-001",
    "name": "실리콘 웨이퍼-8인치",
    "avg_production_time": 1.5,
    "yield_rate": 0.90,
    "stock": 150
  }
}
```

### orders.json
```json
{
  "ORD-20260508-0001": {
    "order_id": "ORD-20260508-0001",
    "sample_id": "S-001",
    "customer_name": "삼성전자 파운드리",
    "quantity": 100,
    "status": "RESERVED"
  }
}
```

---

## 레이어 역할 분리

| 레이어 | 담당 | 금지 |
|--------|------|------|
| generator/ | 더미 데이터 생성 (순수 Python dict 반환) | 파일 I/O |
| repository/ | JSON 파일 읽기·쓰기 | 데이터 생성 로직 |
| config.py | 경로 및 기본값 상수 정의 | 비즈니스 로직 |
| main.py | 메뉴 루프 + 레이어 연결 | 직접 파일 I/O, 데이터 생성 |
