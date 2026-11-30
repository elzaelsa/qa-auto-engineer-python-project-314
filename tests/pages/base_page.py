from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from tests.config import base_url


class BasePage:
    WAIT_TIMEOUT = 10

    SAVE_BUTTON = (
        By.CSS_SELECTOR,
        'button[aria-label="Save"]',
    )
    DELETE_BUTTON = (
        By.CSS_SELECTOR,
        'button[aria-label="Delete"]',
    )
    CREATE_BUTTON = (
        By.CSS_SELECTOR,
        'a[aria-label="Create"]',
    )
    TITLE = (
        By.ID,
        "react-admin-title",
    )

    PATH = ""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(
            driver,
            self.WAIT_TIMEOUT,
            ignored_exceptions=(StaleElementReferenceException,),
        )

    def open(self):
        self.driver.get(f"{base_url()}{self.PATH}")
        return self

    def visible(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    def click(self, locator):
        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )
        element.click()
        return element

    def fill_field(self, locator, value):
        field = self.visible(locator)

        self.driver.execute_script(
            """
            const field = arguments[0];

            const prototype = field.tagName.toLowerCase() === 'textarea'
                ? window.HTMLTextAreaElement.prototype
                : window.HTMLInputElement.prototype;

            const setter = Object.getOwnPropertyDescriptor(
                prototype,
                'value'
            ).set;

            setter.call(field, '');

            field.dispatchEvent(
                new Event('input', { bubbles: true })
            );

            field.dispatchEvent(
                new Event('change', { bubbles: true })
            );
            """,
            field,
        )

        field.send_keys(value)

    def eventually(self, condition):
        return self.wait.until(condition)

    def select_option(self, combobox, text):
        self.click(combobox)

        option = (
            By.XPATH,
            f"//*[@role='option' and normalize-space(.)='{text}']",
        )

        self.click(option)

        self.eventually(
            EC.invisibility_of_element_located(
                (By.CSS_SELECTOR, '[role="listbox"]')
            )
        )