import logging
import requests

logger = logging.getLogger("calc_app")


class Calculator:
    def add(self, a: float, b: float) -> float:
        res = a + b
        logger.info("add: %s + %s = %s", a, b, res)
        return res

    def sub(self, a: float, b: float) -> float:
        res = a - b
        logger.info("sub: %s - %s = %s", a, b, res)
        return res

    def mul(self, a: float, b: float) -> float:
        res = a * b
        logger.info("mul: %s * %s = %s", a, b, res)
        return res

    def div(self, a: float, b: float) -> float:
        if b == 0:
            logger.error("div by zero: %s / %s", a, b)
            raise ZeroDivisionError("Деление на ноль запрещено")
        res = a / b
        logger.info("div: %s / %s = %s", a, b, res)
        return res


def fetch_status(url: str = "https://httpbin.org/status/200", timeout: float = 5.0):
    try:
        resp = requests.get(url, timeout=timeout)
        logger.info("GET %s -> %s", url, resp.status_code)
        return resp.status_code
    except requests.RequestException as err:
        logger.warning("Request failed for %s: %s", url, err)
        return None


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
    )
    calc = Calculator()
    print("2 + 3 =", calc.add(2, 3))
    print("10 - 4 =", calc.sub(10, 4))
    print("3 * 5 =", calc.mul(3, 5))
    print("8 / 2 =", calc.div(8, 2))
    fetch_status()
