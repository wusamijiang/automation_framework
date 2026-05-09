from selenium.webdriver.common.by import By

from ui.pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    FLASH_MESSAGE = (By.ID, "flash")

    def load(self, path: str) -> None:
        self.open(path)

    def login(self, username: str, password: str) -> None:
        self.input_text(self.USERNAME, username)
        self.input_text(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)

    def success_message(self) -> str:
        return self.text_of(self.FLASH_MESSAGE)
