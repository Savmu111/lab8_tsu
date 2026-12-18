import logging
import requests

logger = logging.getLogger("calc_app")


class Calculator:
    def add(self, a: float, b: float) -> float:
        raise NotImplementedError

    def sub(self, a: float, b: float) -> float:
        raise NotImplementedError

    def mul(self, a: float, b: float) -> float:
        raise NotImplementedError

    def div(self, a: float, b: float) -> float:
        raise NotImplementedError


def fetch_status(url: str = "https://httpbin.org/status/200", timeout: float = 5.0):
    return requests.get(url, timeout=timeout).status_code


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
    )
    logger.info("Калькулятор инициализирован")