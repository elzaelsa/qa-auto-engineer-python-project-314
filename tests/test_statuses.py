
import os

from tests.helpers import authorize
from tests.pages.statuses_page import StatusesPage
from tests.pages.status_form_page import StatusFormPage


def test_create_status(browser):
    driver = browser
    authorize(driver)

    driver.get(os.environ["APP_BASE_URL"] + "/#/task_statuses")

    statuses_page = StatusesPage(driver)
    statuses_page.is_opened()
    statuses_page.open_create_form()

    status_form = StatusFormPage(driver)
    assert status_form.is_opened()

    name = "In Progress"
    slug = "in_progress"

    status_form.create_status(name, slug)

    driver.get(os.environ["APP_BASE_URL"] + "/#/task_statuses")

    statuses_page.is_opened()

    rows = driver.find_elements(*StatusesPage.STATUS_ROWS)

    assert any(
        statuses_page.get_status_data(row) == {
            "name": name,
            "slug": slug,
        }
        for row in rows
    )


def test_statuses_list(browser):
    driver = browser
    authorize(driver)

    driver.get(os.environ["APP_BASE_URL"] + "/#/task_statuses")

    statuses_page = StatusesPage(driver)
    statuses_page.is_opened()

    statuses_count = statuses_page.get_statuses_count()

    assert statuses_count > 0

    rows = driver.find_elements(*StatusesPage.STATUS_ROWS)

    assert len(rows) == statuses_count

    for row in rows:
        status = statuses_page.get_status_data(row)

        assert status["name"]
        assert status["slug"]


def test_edit_status(browser):
    driver = browser
    authorize(driver)

    driver.get(os.environ["APP_BASE_URL"] + "/#/task_statuses")

    statuses_page = StatusesPage(driver)
    statuses_page.is_opened()

    original_name = "To Review"
    new_name = "To-Review Updated"
    new_slug = "to-review-updated"

    statuses_page.open_status(original_name)

    status_form = StatusFormPage(driver)
    assert status_form.is_opened()

    status_form.update_status(new_name, new_slug)

    driver.get(os.environ["APP_BASE_URL"] + "/#/task_statuses")

    statuses_page.is_opened()

    rows = driver.find_elements(*StatusesPage.STATUS_ROWS)

    assert any(
        statuses_page.get_status_data(row) == {
            "name": new_name,
            "slug": new_slug,
        }
        for row in rows
    )


def test_delete_status(browser):
    driver = browser
    authorize(driver)

    driver.get(os.environ["APP_BASE_URL"] + "/#/task_statuses")

    statuses_page = StatusesPage(driver)
    statuses_page.is_opened()

    status_name = "Published"

    statuses_page.select_status(status_name)
    statuses_page.delete_selected_statuses()

    driver.get(os.environ["APP_BASE_URL"] + "/#/task_statuses")
    statuses_page.is_opened()

    rows = driver.find_elements(*StatusesPage.STATUS_ROWS)

    assert not any(
        statuses_page.get_status_data(row)["name"] == status_name
        for row in rows
    )


def test_bulk_delete_statuses(browser):
    driver = browser
    authorize(driver)

    driver.get(os.environ["APP_BASE_URL"] + "/#/task_statuses")

    statuses_page = StatusesPage(driver)
    statuses_page.is_opened()

    statuses_to_delete = [
        "To Review",
        "To Be Fixed",
    ]

    for name in statuses_to_delete:
        statuses_page.select_status(name)

    statuses_page.delete_selected_statuses()

    driver.get(os.environ["APP_BASE_URL"] + "/#/task_statuses")
    statuses_page.is_opened()

    rows = driver.find_elements(*StatusesPage.STATUS_ROWS)

    remaining_names = [
        statuses_page.get_status_data(row)["name"]
        for row in rows
    ]

    for name in statuses_to_delete:
        assert name not in remaining_names
