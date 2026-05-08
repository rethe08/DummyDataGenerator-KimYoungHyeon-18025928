import os

# 실행 위치에 무관하게 config.py 기준 절대경로 사용
_BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(_BASE_DIR, "data")
SAMPLES_FILE = os.path.join(DATA_DIR, "samples.json")
ORDERS_FILE = os.path.join(DATA_DIR, "orders.json")
DEFAULT_SAMPLE_COUNT = 5
DEFAULT_ORDER_COUNT = 10
