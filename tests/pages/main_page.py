from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.support.ui import WebDriverWait

from tests.pages.base_page import BasePage


class MainPage(BasePage):
    PATH = ""
    CONTENT = (By.CSS_SELECTOR, "main")
    STABLE_CHECKS = 4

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
            self.visible(self.PROFILE_BUTTON)  # признак входа: кнопка профиля

            streak = 0

            def content_is_stable(driver):
                nonlocal streak
                has_text = bool(driver.find_element(*self.CONTENT).text.strip())
                streak = streak + 1 if has_text else 0
                return streak >= self.STABLE_CHECKS

            WebDriverWait(
                self.driver,
                10,
                poll_frequency=0.1,
                ignored_exceptions=(StaleElementReferenceException,),
            ).until(
                content_is_stable,
                message="После входа основная область пуста или пропала",
            )
            return True

    def logout(self):
        self.click(self.PROFILE_BUTTON)
        self.click(self.LOGOUT_BUTTON)

    def is_closed(self):
        return self.eventually(EC.invisibility_of_element_located(self.TITLE))
