import random
import datetime


class OrderGenerator:
    """더미 Order 데이터를 순수 Python dict 리스트로 생성한다.
    파일 I/O 및 외부 모듈(config, repository) import 없음.
    """

    CUSTOMER_POOL = [
        "삼성전자 파운드리",
        "SK하이닉스",
        "LG이노텍",
        "DB하이텍",
        "네패스",
        "동부하이텍",
    ]

    STATUS_POOL = [
        "RESERVED",
        "PRODUCING",
        "CONFIRMED",
        "RELEASE",
    ]

    def generate(self, count: int, sample_ids: list) -> list:
        """count 개수만큼 Order dict를 생성하여 반환한다.

        order_id 순번은 매 호출마다 0001부터 시작한다.
        중복 order_id 처리는 JsonWriter의 책임이며 Generator는 순수 생성만 담당한다.

        Args:
            count: 생성할 Order 개수
            sample_ids: sample_id 풀 (비어있으면 ValueError 발생)

        Returns:
            list[dict]: Order dict 리스트

        Raises:
            ValueError: sample_ids가 빈 리스트인 경우
        """
        if not sample_ids:
            raise ValueError("sample_ids는 비어있을 수 없습니다.")

        today = datetime.date.today().strftime("%Y%m%d")
        orders = []
        for i in range(1, count + 1):
            order = {
                "order_id": f"ORD-{today}-{i:04d}",
                "sample_id": random.choice(sample_ids),
                "customer_name": random.choice(self.CUSTOMER_POOL),
                "quantity": random.randint(10, 500),
                "status": random.choice(self.STATUS_POOL),
            }
            orders.append(order)
        return orders
