from typing import Any

from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.remote.webdriver import WebDriver


class DriverFactory:
    @staticmethod
    def create_driver(config: dict[str, Any]) -> WebDriver:
        browser = config.get("browser", "chrome").lower()
        if browser != "chrome":
            raise ValueError(f"Unsupported browser: {browser}. Current framework default is Chrome.")

        options = ChromeOptions()
        options.add_argument("--window-size=1440,900")
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")

        if config.get("headless", False):
            options.add_argument("--headless=new")

        driver = webdriver.Chrome(options=options)
        driver.implicitly_wait(0)
        return driver
