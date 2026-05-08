import json
import os
import pytest
from repository.json_writer import JsonWriter


@pytest.fixture
def writer(tmp_path):
    """tmp_path 픽스처를 이용해 임시 디렉토리에 JsonWriter 인스턴스를 생성한다."""
    samples_file = str(tmp_path / "samples.json")
    orders_file = str(tmp_path / "orders.json")
    return JsonWriter(samples_file, orders_file)


@pytest.fixture
def sample_list():
    return [
        {"id": "S-001", "name": "실리콘 웨이퍼-8인치", "avg_production_time": 1.5, "yield_rate": 0.90, "stock": 150},
        {"id": "S-002", "name": "GaN 에피택셜-4인치", "avg_production_time": 0.8, "yield_rate": 0.85, "stock": 200},
    ]


@pytest.fixture
def order_list():
    return [
        {"order_id": "ORD-20260508-0001", "sample_id": "S-001", "customer_name": "삼성전자 파운드리", "quantity": 100, "status": "RESERVED"},
        {"order_id": "ORD-20260508-0002", "sample_id": "S-002", "customer_name": "SK하이닉스", "quantity": 200, "status": "PRODUCING"},
    ]


def test_append_samples_new_file(writer, sample_list):
    """파일이 없을 때 samples를 추가하면 반환값이 추가 건수와 같아야 한다."""
    added = writer.append_samples(sample_list)
    assert added == len(sample_list)


def test_append_samples_skip_duplicate(writer, sample_list):
    """중복 id가 포함된 목록을 전달하면 반환값이 비중복 건수만이어야 한다."""
    # 최초 추가
    writer.append_samples(sample_list)
    # 기존 항목 1개 + 새 항목 1개 추가 시도
    new_sample = {"id": "S-003", "name": "SiC 파워기판-6인치", "avg_production_time": 1.2, "yield_rate": 0.88, "stock": 100}
    mixed = [sample_list[0], new_sample]  # S-001(중복) + S-003(신규)
    added = writer.append_samples(mixed)
    assert added == 1


def test_append_orders_new_file(writer, order_list):
    """파일이 없을 때 orders를 추가하면 반환값이 추가 건수와 같아야 한다."""
    added = writer.append_orders(order_list)
    assert added == len(order_list)


def test_append_orders_skip_duplicate(writer, order_list):
    """중복 order_id가 포함된 목록을 전달하면 반환값이 비중복 건수만이어야 한다."""
    # 최초 추가
    writer.append_orders(order_list)
    # 기존 항목 1개 + 새 항목 1개 추가 시도
    new_order = {"order_id": "ORD-20260508-0003", "sample_id": "S-001", "customer_name": "LG이노텍", "quantity": 50, "status": "CONFIRMED"}
    mixed = [order_list[0], new_order]  # 0001(중복) + 0003(신규)
    added = writer.append_orders(mixed)
    assert added == 1


def test_clear_all_resets_both_files(writer, sample_list, order_list, tmp_path):
    """clear_all() 호출 후 두 파일 모두 {} 상태여야 한다."""
    writer.append_samples(sample_list)
    writer.append_orders(order_list)
    writer.clear_all()

    samples_file = str(tmp_path / "samples.json")
    orders_file = str(tmp_path / "orders.json")

    with open(samples_file, "r", encoding="utf-8") as f:
        assert json.load(f) == {}

    with open(orders_file, "r", encoding="utf-8") as f:
        assert json.load(f) == {}


def test_read_sample_ids_returns_ids(writer, sample_list):
    """samples 추가 후 read_sample_ids()가 id 리스트를 반환해야 한다."""
    writer.append_samples(sample_list)
    ids = writer.read_sample_ids()
    expected_ids = [s["id"] for s in sample_list]
    assert sorted(ids) == sorted(expected_ids)


def test_read_sample_ids_empty_when_no_file(writer):
    """파일이 없을 때 read_sample_ids()는 빈 리스트를 반환해야 한다."""
    ids = writer.read_sample_ids()
    assert ids == []
