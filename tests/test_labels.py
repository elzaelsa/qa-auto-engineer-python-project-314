
import os
from uuid import uuid4

from tests.helpers import authorize
from tests.pages.labels_page import LabelsPage
from tests.pages.label_form_page import LabelFormPage


def test_create_label(browser):
    driver = browser
    authorize(driver)

    driver.get(os.environ["APP_BASE_URL"] + "/#/labels")

    labels_page = LabelsPage(driver)
    labels_page.is_opened()
    labels_page.open_create_form()

    label_form = LabelFormPage(driver)
    assert label_form.is_opened()

    name = f"test-label-{uuid4().hex[:8]}"

    label_form.create_label(name)

    driver.get(os.environ["APP_BASE_URL"] + "/#/labels")
    labels_page.is_opened()

    rows = driver.find_elements(*LabelsPage.STATUS_ROWS)

    assert any(
        labels_page.get_label_data(row)["name"] == name
        for row in rows
    )


def test_labels_list(browser):
    driver = browser
    authorize(driver)

    driver.get(os.environ["APP_BASE_URL"] + "/#/labels")

    labels_page = LabelsPage(driver)
    labels_page.is_opened()

    labels_count = labels_page.get_labels_count()

    assert labels_count > 0

    rows = driver.find_elements(*LabelsPage.STATUS_ROWS)

    assert len(rows) == labels_count

    for row in rows:
        assert labels_page.get_label_data(row)["name"]


def test_delete_label(browser):
    driver = browser
    authorize(driver)

    driver.get(os.environ["APP_BASE_URL"] + "/#/labels")

    labels_page = LabelsPage(driver)
    labels_page.is_opened()

    name = "critical"

    labels_page.select_label(name)
    labels_page.delete_selected_labels()

    driver.get(os.environ["APP_BASE_URL"] + "/#/labels")
    labels_page.is_opened()

    rows = driver.find_elements(*LabelsPage.STATUS_ROWS)

    assert not any(
        labels_page.get_label_data(row)["name"] == name
        for row in rows
    )


def test_bulk_delete_labels(browser):
    driver = browser
    authorize(driver)

    driver.get(os.environ["APP_BASE_URL"] + "/#/labels")

    labels_page = LabelsPage(driver)
    labels_page.is_opened()

    names = ["feature", "enhancement"]

    for name in names:
        labels_page.select_label(name)

    labels_page.delete_selected_labels()

    driver.get(os.environ["APP_BASE_URL"] + "/#/labels")
    labels_page.is_opened()

    rows = driver.find_elements(*LabelsPage.STATUS_ROWS)

    remaining_names = [
        labels_page.get_label_data(row)["name"]
        for row in rows
    ]

    for name in names:
        assert name not in remaining_names


def test_edit_label(browser):
    driver = browser
    authorize(driver)

    driver.get(os.environ["APP_BASE_URL"] + "/#/labels")

    labels_page = LabelsPage(driver)
    labels_page.is_opened()

    original_name = "feature"
    new_name = "feature Updated"

    labels_page.open_label(original_name)

    label_form = LabelFormPage(driver)
    assert label_form.is_opened()

    label_form.update_label(new_name)

    driver.get(os.environ["APP_BASE_URL"] + "/#/labels")
    labels_page.is_opened()

    rows = driver.find_elements(*LabelsPage.STATUS_ROWS)

    assert any(
        labels_page.get_label_data(row)["name"] == new_name
        for row in rows
    )
