from selenium.webdriver.common.by import By

from tests.pages.base_page import BasePage


class LoginPage(BasePage):
    PATH = ""

    USERNAME = (By.NAME, "username")
    PASSWORD = (By.NAME, "password")
    SUBMIT_BUTTON = (
        By.CSS_SELECTOR,
        'button[type="submit"]',
    )

    def login(self, username, password):
        self.fill_field(self.USERNAME, username)
        self.fill_field(self.PASSWORD, password)
        self.click(self.SUBMIT_BUTTON)

    def is_opened(self):
        return self.visible(self.USERNAME)
