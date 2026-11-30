
import os
import uuid

from selenium.webdriver.common.by import By

from tests.helpers import authorize
from tests.pages.tasks_board_page import TasksBoardPage
from tests.pages.task_form_page import TaskFormPage
from tests.pages.status_form_page import StatusFormPage
from tests.pages.statuses_page import StatusesPage


def test_tasks_board(browser):
    driver = browser
    authorize(driver)

    driver.get(os.environ["APP_BASE_URL"] + "/#/tasks")

    tasks_page = TasksBoardPage(driver)

    assert tasks_page.is_opened()
    assert tasks_page.get_columns_count() == 5
    assert tasks_page.get_all_cards_count() > 0


def test_create_task(browser):
    driver = browser
    authorize(driver)

    driver.get(os.environ["APP_BASE_URL"] + "/#/tasks")

    board_page = TasksBoardPage(driver)
    board_page.is_opened()

    board_page.open_create_form()

    task_form = TaskFormPage(driver)
    assert task_form.is_opened()

    title = f"Test task {uuid.uuid4().hex[:8]}"

    task_form.select_assignee("john@google.com")
    task_form.select_status("To Review")
    task_form.create_task(title)

    driver.get(os.environ["APP_BASE_URL"] + "/#/tasks")

    board_page.is_opened()

    card = board_page.get_card_by_title(title)

    assert card is not None

    column_cards = board_page.get_column_cards("2")

    assert any(
        item.find_element(*board_page.CARD_TITLE).text == title
        for item in column_cards
    )


def test_filter_by_assignee(browser):
    driver = browser
    authorize(driver)

    driver.get(os.environ["APP_BASE_URL"] + "/#/tasks")

    board_page = TasksBoardPage(driver)
    board_page.is_opened()

    initial_count = board_page.get_all_cards_count()
    assert initial_count > 0

    board_page.filter_by_assignee("john@google.com")

    assignee_count = board_page.get_all_cards_count()

    assert assignee_count > 0
    assert assignee_count <= initial_count

    board_page.clear_filter(board_page.ASSIGNEE_FILTER)

    board_page.wait.until(
        lambda driver: (
            board_page.get_all_cards_count() == initial_count
        )
    )


def test_filter_by_status(browser):
    driver = browser
    authorize(driver)

    driver.get(os.environ["APP_BASE_URL"] + "/#/tasks")

    board_page = TasksBoardPage(driver)
    board_page.is_opened()

    board_page.filter_by_status("To Review")

    status_filter = board_page.wait.until(
        lambda driver: driver.find_element(
            By.CSS_SELECTOR,
            'div[data-source="status_id"] input[name="status_id"]',
        )
    )

    selected_status = status_filter.get_attribute("value")

    assert selected_status, "Фильтр статуса не применился"

    board_page.wait.until(
        lambda driver: all(
            len(board_page.get_column_cards(status_id)) == 0
            for status_id in ["1", "3", "4", "5"]
        )
    )

    status_count = board_page.get_all_cards_count()

    assert status_count > 0

    other_columns_cards = [
        card
        for status_id in ["1", "3", "4", "5"]
        for card in board_page.get_column_cards(status_id)
    ]

    assert len(other_columns_cards) == 0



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

    # Ждём появления обновлённого статуса в списке
    row = statuses_page.get_item(new_name)

    assert statuses_page.get_status_data(row) == {
        "name": new_name,
        "slug": new_slug,
    }



def test_move_task_between_columns(browser):
    driver = browser
    authorize(driver)

    driver.get(os.environ["APP_BASE_URL"] + "/#/tasks")

    board_page = TasksBoardPage(driver)
    board_page.is_opened()

    task_title = "Task 5"

    source_cards = board_page.get_column_cards("1")

    assert any(
        card.find_element(*board_page.CARD_TITLE).text.strip()
        == task_title
        for card in source_cards
    )

    board_page.drag_card_to_column(task_title, "2")

    board_page.wait.until(
        lambda driver: any(
            card.find_element(*board_page.CARD_TITLE).text.strip()
            == task_title
            for card in board_page.get_column_cards("2")
        )
    )

    target_cards = board_page.get_column_cards("2")

    assert any(
        card.find_element(*board_page.CARD_TITLE).text.strip()
        == task_title
        for card in target_cards
    )

    source_cards = board_page.get_column_cards("1")

    assert not any(
        card.find_element(*board_page.CARD_TITLE).text.strip()
        == task_title
        for card in source_cards
    )


def test_delete_task(browser):
    driver = browser
    authorize(driver)

    driver.get(os.environ["APP_BASE_URL"] + "/#/tasks")

    board_page = TasksBoardPage(driver)
    board_page.is_opened()

    task_title = "Task 5"

    task = board_page.get_card_by_title(task_title)
    assert task

    cards_before = board_page.get_all_cards_count()

    board_page.open_card_edit(task_title)

    task_form = TaskFormPage(driver)
    assert task_form.is_opened()

    task_form.delete()

    expected_count = cards_before - 1

    # Ждём загрузки карточек и исчезновения удалённой задачи
    board_page.wait.until(
        lambda driver: (
            board_page.get_all_cards_count() == expected_count
            and not any(
                task_title == card.find_element(
                    *board_page.CARD_TITLE
                ).text.strip()
                for card in board_page.get_all_cards()
            )
        )
    )

    assert board_page.get_all_cards_count() == expected_count
