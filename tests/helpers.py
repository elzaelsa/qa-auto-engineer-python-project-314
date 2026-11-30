from tests.config import (
    TEST_PASSWORD,
    TEST_USERNAME,
    base_url,
)
from tests.pages.login_page import LoginPage
from tests.pages.main_page import MainPage


def authorize(driver):
    driver.get(base_url())

    login_page = LoginPage(driver)
    login_page.login(TEST_USERNAME, TEST_PASSWORD)

    main_page = MainPage(driver)
    assert main_page.is_opened()
