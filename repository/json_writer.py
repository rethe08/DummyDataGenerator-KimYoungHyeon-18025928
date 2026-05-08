import json
import os


class JsonWriter:
    """JSON 파일 읽기·쓰기를 담당한다.
    데이터 생성 로직은 포함하지 않으며, generator 모듈 import 없음.
    """

    def __init__(self, samples_file: str, orders_file: str):
        """JSON 파일 경로를 인수로 수신하여 저장한다.

        Args:
            samples_file: samples.json 파일 경로
            orders_file: orders.json 파일 경로
        """
        self._samples_file = samples_file
        self._orders_file = orders_file

    def _read_json(self, file_path: str) -> dict:
        """JSON 파일을 읽어 dict로 반환한다. 파일 없으면 빈 dict 반환."""
        if not os.path.exists(file_path):
            return {}
        with open(file_path, "r", encoding="utf-8") as f:
            try:
                data = json.load(f)
                if not isinstance(data, dict):
                    return {}
                return data
            except (json.JSONDecodeError, ValueError):
                return {}

    def _write_json(self, file_path: str, data: dict) -> None:
        """dict를 JSON 파일에 저장한다 (indent=2)."""
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def append_samples(self, samples: list) -> int:
        """기존 samples_file에 samples를 추가한다.

        "id" 키로 중복 여부를 판단하며, 중복 항목은 스킵한다.

        Args:
            samples: 추가할 Sample dict 리스트

        Returns:
            int: 실제로 추가된 건수
        """
        existing = self._read_json(self._samples_file)
        added = 0
        for sample in samples:
            key = sample["id"]
            if key not in existing:
                existing[key] = sample
                added += 1
        self._write_json(self._samples_file, existing)
        return added

    def append_orders(self, orders: list) -> int:
        """기존 orders_file에 orders를 추가한다.

        "order_id" 키로 중복 여부를 판단하며, 중복 항목은 스킵한다.

        Args:
            orders: 추가할 Order dict 리스트

        Returns:
            int: 실제로 추가된 건수
        """
        existing = self._read_json(self._orders_file)
        added = 0
        for order in orders:
            key = order["order_id"]
            if key not in existing:
                existing[key] = order
                added += 1
        self._write_json(self._orders_file, existing)
        return added

    def read_sample_ids(self) -> list:
        """현재 samples_file에 저장된 모든 id 값을 리스트로 반환한다.

        파일이 없거나 비어있으면 빈 리스트를 반환한다.

        Returns:
            list[str]: 저장된 Sample id 리스트
        """
        existing = self._read_json(self._samples_file)
        return [v["id"] for v in existing.values() if "id" in v]

    def clear_all(self) -> None:
        """samples_file과 orders_file 모두 빈 dict({})로 초기화한다."""
        self._write_json(self._samples_file, {})
        self._write_json(self._orders_file, {})
