import pytest
from generator.sample_generator import SampleGenerator


@pytest.fixture
def generator():
    return SampleGenerator()


def test_generate_correct_count(generator):
    """generate(5) 호출 시 반환 리스트 길이가 5여야 한다."""
    result = generator.generate(5)
    assert len(result) == 5


def test_generate_unique_ids(generator):
    """생성된 모든 id 값이 중복 없이 고유해야 한다."""
    result = generator.generate(6)
    ids = [s["id"] for s in result]
    assert len(ids) == len(set(ids))


def test_generate_valid_yield_rate(generator):
    """모든 yield_rate가 0.70 이상 0.99 이하여야 한다."""
    result = generator.generate(20)
    for sample in result:
        assert 0.70 <= sample["yield_rate"] <= 0.99, (
            f"yield_rate {sample['yield_rate']} is out of range [0.70, 0.99]"
        )


def test_generate_valid_avg_time(generator):
    """모든 avg_production_time이 0.1 이상 2.0 이하여야 한다."""
    result = generator.generate(20)
    for sample in result:
        assert 0.1 <= sample["avg_production_time"] <= 2.0, (
            f"avg_production_time {sample['avg_production_time']} is out of range [0.1, 2.0]"
        )


def test_generate_valid_stock(generator):
    """모든 stock이 0 이상 500 이하의 정수여야 한다."""
    result = generator.generate(20)
    for sample in result:
        assert isinstance(sample["stock"], int), (
            f"stock {sample['stock']} is not an int"
        )
        assert 0 <= sample["stock"] <= 500, (
            f"stock {sample['stock']} is out of range [0, 500]"
        )


def test_generate_required_keys(generator):
    """반환 dict에 5개 필수 키(id, name, avg_production_time, yield_rate, stock)가 모두 포함되어야 한다."""
    required_keys = {"id", "name", "avg_production_time", "yield_rate", "stock"}
    result = generator.generate(3)
    for sample in result:
        assert required_keys == set(sample.keys()), (
            f"Sample keys {set(sample.keys())} do not match required keys {required_keys}"
        )
