
import pytest
from selenium import webdriver

from tests.helpers import authorize


@pytest.fixture
def browser():
    options = webdriver.ChromeOptions()

    options.add_experimental_option(
        "prefs",
        {
            "profile.password_manager_leak_detection": False,
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
        },
    )

    driver = webdriver.Chrome(options=options)

    try:
        yield driver
    finally:
        driver.quit()


@pytest.fixture
def authorized_browser(browser):
    authorize(browser)
    return browser
