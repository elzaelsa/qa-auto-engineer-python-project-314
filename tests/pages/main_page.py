from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from tests.pages.base_page import BasePage


class MainPage(BasePage):
    PATH = ""
    CONTENT = (By.CSS_SELECTOR, "main")

    PROFILE_BUTTON = (
        By.CSS_SELECTOR,
        'button[aria-label="Profile"]',
    )
    LOGOUT_BUTTON = (
        By.CSS_SELECTOR,
        "li.logout",
    )

    def is_opened(self):
        self.visible(self.TITLE)
        self.wait.until(
            lambda driver: driver.find_element(*self.CONTENT).text.strip(),
            message="После входа основная область пуста",
        )
        return True

    def logout(self):
        self.click(self.PROFILE_BUTTON)
        self.click(self.LOGOUT_BUTTON)

    def is_closed(self):
        return self.eventually(EC.invisibility_of_element_located(self.TITLE))
