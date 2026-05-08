import config
from generator.sample_generator import SampleGenerator
from generator.order_generator import OrderGenerator
from repository.json_writer import JsonWriter


def _get_count(prompt: str, default: int) -> int:
    """사용자 입력에서 개수를 받는다. 빈 입력 시 default 반환."""
    raw = input(prompt).strip()
    if raw == "":
        return default
    try:
        value = int(raw)
        if value <= 0:
            print("1 이상의 숫자를 입력하세요. 기본값을 사용합니다.")
            return default
        return value
    except ValueError:
        print("숫자가 아닙니다. 기본값을 사용합니다.")
        return default


def _print_menu():
    print()
    print("=" * 40)
    print("  반도체 시료 더미 데이터 생성 Tool")
    print("=" * 40)
    print("  [1] Sample 더미 생성")
    print("  [2] Order 더미 생성")
    print("  [3] Sample + Order 동시 생성")
    print("  [C] 전체 데이터 초기화")
    print("  [0] 종료")
    print("=" * 40)


def main():
    sample_gen = SampleGenerator()
    order_gen = OrderGenerator()
    writer = JsonWriter(config.SAMPLES_FILE, config.ORDERS_FILE)

    while True:
        _print_menu()
        choice = input("선택: ").strip().upper()

        if choice == "1":
            count = _get_count(
                f"Sample 개수 (기본값 {config.DEFAULT_SAMPLE_COUNT}): ",
                config.DEFAULT_SAMPLE_COUNT,
            )
            samples = sample_gen.generate(count)
            added = writer.append_samples(samples)
            print(f"{added}개의 Sample이 추가되었습니다.")

        elif choice == "2":
            count = _get_count(
                f"Order 개수 (기본값 {config.DEFAULT_ORDER_COUNT}): ",
                config.DEFAULT_ORDER_COUNT,
            )
            sample_ids = writer.read_sample_ids()
            if not sample_ids:
                print("먼저 Sample을 생성하세요.")
                continue
            orders = order_gen.generate(count, sample_ids)
            added = writer.append_orders(orders)
            print(f"{added}개의 Order가 추가되었습니다.")

        elif choice == "3":
            sample_count = _get_count(
                f"Sample 개수 (기본값 {config.DEFAULT_SAMPLE_COUNT}): ",
                config.DEFAULT_SAMPLE_COUNT,
            )
            order_count = _get_count(
                f"Order 개수 (기본값 {config.DEFAULT_ORDER_COUNT}): ",
                config.DEFAULT_ORDER_COUNT,
            )
            # Sample 생성
            samples = sample_gen.generate(sample_count)
            added_samples = writer.append_samples(samples)
            print(f"{added_samples}개의 Sample이 추가되었습니다.")
            # Order 생성
            sample_ids = writer.read_sample_ids()
            orders = order_gen.generate(order_count, sample_ids)
            added_orders = writer.append_orders(orders)
            print(f"{added_orders}개의 Order가 추가되었습니다.")

        elif choice == "C":
            confirm = input("정말 초기화하시겠습니까? (y/N) ").strip()
            if confirm in ("y", "Y"):
                writer.clear_all()
                print("초기화되었습니다.")
            else:
                print("취소되었습니다.")

        elif choice == "0":
            print("종료합니다.")
            break

        else:
            print("잘못된 입력입니다.")


if __name__ == "__main__":
    main()
