from selenium.webdriver.common.by import By

from tests.config import base_url


def test_smoke(browser):
    browser.get(base_url())

    assert browser.title == "Task manager"

    assert browser.find_element(
        By.NAME,
        "username",
    )

    assert browser.find_element(
        By.NAME,
        "password",
    )

    assert browser.find_element(
        By.CSS_SELECTOR,
        'button[type="submit"]',
    )
