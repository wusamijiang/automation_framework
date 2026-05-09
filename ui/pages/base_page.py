from urllib.parse import urljoin

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver: WebDriver, base_url: str, timeout: int = 10) -> None:
        self.driver = driver
        self.base_url = base_url.rstrip("/") + "/"
        self.timeout = timeout

    def open(self, path: str = "") -> None:
        self.driver.get(urljoin(self.base_url, path.lstrip("/")))

    def find(self, locator: tuple[str, str]) -> WebElement:
        return WebDriverWait(self.driver, self.timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def click(self, locator: tuple[str, str]) -> None:
        WebDriverWait(self.driver, self.timeout).until(EC.element_to_be_clickable(locator)).click()

    def input_text(self, locator: tuple[str, str], value: str, clear_first: bool = True) -> None:
        element = self.find(locator)
        if clear_first:
            element.clear()
        element.send_keys(value)

    def text_of(self, locator: tuple[str, str]) -> str:
        return self.find(locator).text
