import pytest
from generator.order_generator import OrderGenerator


@pytest.fixture
def generator():
    return OrderGenerator()


@pytest.fixture
def sample_ids():
    return ["S-001", "S-002", "S-003", "S-004", "S-005"]


def test_generate_correct_count(generator, sample_ids):
    """generate(10, ids) 호출 시 반환 리스트 길이가 10이어야 한다."""
    result = generator.generate(10, sample_ids)
    assert len(result) == 10


def test_generate_unique_ids(generator, sample_ids):
    """생성된 모든 order_id 값이 중복 없이 고유해야 한다."""
    result = generator.generate(10, sample_ids)
    order_ids = [o["order_id"] for o in result]
    assert len(order_ids) == len(set(order_ids))


def test_generate_valid_status(generator, sample_ids):
    """모든 status가 STATUS_POOL 4개 값 중 하나여야 한다."""
    result = generator.generate(20, sample_ids)
    for order in result:
        assert order["status"] in OrderGenerator.STATUS_POOL, (
            f"status '{order['status']}' is not in STATUS_POOL"
        )


def test_generate_sample_id_from_pool(generator, sample_ids):
    """모든 sample_id가 전달된 sample_ids 풀 내에 있어야 한다."""
    result = generator.generate(20, sample_ids)
    for order in result:
        assert order["sample_id"] in sample_ids, (
            f"sample_id '{order['sample_id']}' is not in the provided sample_ids pool"
        )


def test_generate_valid_quantity(generator, sample_ids):
    """모든 quantity가 10 이상 500 이하의 정수여야 한다."""
    result = generator.generate(20, sample_ids)
    for order in result:
        assert isinstance(order["quantity"], int), (
            f"quantity {order['quantity']} is not an int"
        )
        assert 10 <= order["quantity"] <= 500, (
            f"quantity {order['quantity']} is out of range [10, 500]"
        )


def test_generate_empty_sample_ids_raises(generator):
    """sample_ids가 빈 리스트이면 ValueError가 발생해야 한다."""
    with pytest.raises(ValueError):
        generator.generate(5, [])
