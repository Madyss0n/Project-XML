import logging
import sys
from pathlib import Path

LOG_DIR = Path(__file__).resolve().parent.parent / "log"
LOG_DIR.mkdir(exist_ok=True)
LOG_FILE = LOG_DIR / "app_log"


def read_log():
    with LOG_FILE.open('rb') as stream:
        stream.seek(0, 2)
        start = max(0, stream.tell() - 256 * 1024)
        stream.seek(start)
        data = stream.read(256 * 1024)
    if start and b'\n' in data:
        data = data.partition(b'\n')[2]
    return '\n'.join(data.decode('utf-8', errors='replace').splitlines()[-500:])

def setup_logger(name: str) -> logging.Logger:
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    logger.propagate = False

    if logger.handlers:
        return logger

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"
    )

    file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
    file_handler.setFormatter(formatter)

    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger
