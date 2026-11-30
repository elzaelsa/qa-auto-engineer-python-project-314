import os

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

    is_ci = (
    os.getenv("GITHUB_ACTIONS", "").lower() == "true"
    or os.getenv("CI", "").lower() in ("true", "1", "yes")
    )

    if is_ci:
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--window-size=1920,1080")
    
    print(f"CI mode: {is_ci}")
    print(f"Chrome arguments: {options.arguments}")

    driver = webdriver.Chrome(options=options)

    try:
        yield driver
    finally:
        driver.quit()


@pytest.fixture
def authorized_browser(browser):
    authorize(browser)
    return browser
