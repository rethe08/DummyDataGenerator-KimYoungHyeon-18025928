import random
import itertools


class SampleGenerator:
    """더미 Sample 데이터를 순수 Python dict 리스트로 생성한다.
    파일 I/O 및 외부 모듈(config, repository) import 없음.
    """

    NAME_POOL = [
        "실리콘 웨이퍼-8인치",
        "GaN 에피택셜-4인치",
        "SiC 파워기판-6인치",
        "포토레지스트-PR7",
        "산화막 웨이퍼-SiO2",
        "질화막 웨이퍼-Si3N4",
    ]

    def generate(self, count: int) -> list:
        """count 개수만큼 Sample dict를 생성하여 반환한다.

        id 순번은 매 호출마다 S-001부터 시작한다.
        중복 ID 처리는 JsonWriter의 책임이며 Generator는 순수 생성만 담당한다.

        Args:
            count: 생성할 Sample 개수

        Returns:
            list[dict]: Sample dict 리스트
        """
        name_cycle = itertools.cycle(self.NAME_POOL)
        samples = []
        for i in range(1, count + 1):
            sample = {
                "id": f"S-{i:03d}",
                "name": next(name_cycle),
                "avg_production_time": round(random.uniform(0.1, 2.0), 1),
                "yield_rate": round(random.uniform(0.70, 0.99), 2),
                "stock": random.randint(0, 500),
            }
            samples.append(sample)
        return samples
