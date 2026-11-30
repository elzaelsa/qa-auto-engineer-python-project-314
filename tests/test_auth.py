from tests.config import (
    TEST_PASSWORD,
    TEST_USERNAME,
    base_url,
)
from tests.pages.login_page import LoginPage
from tests.pages.main_page import MainPage


def test_successful_login(browser):
    browser.get(base_url())

    login_page = LoginPage(browser)
    login_page.login(TEST_USERNAME, TEST_PASSWORD)

    main_page = MainPage(browser)

    assert main_page.is_opened()


def test_successful_logout(browser):
    browser.get(base_url())

    login_page = LoginPage(browser)
    login_page.login(TEST_USERNAME, TEST_PASSWORD)

    main_page = MainPage(browser)

    assert main_page.is_opened()

    main_page.logout()

    assert main_page.is_closed()
    assert login_page.is_opened()
