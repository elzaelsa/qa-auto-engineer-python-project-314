import os
import uuid

from selenium.webdriver.common.by import By

from tests.helpers import authorize
from tests.pages.task_form_page import TaskFormPage
from tests.pages.tasks_board_page import TasksBoardPage
from tests.pages.task_show_page import TaskShowPage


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
    
    content = f"Test task content {uuid.uuid4().hex[:8]}"

    task_form.select_assignee("john@google.com")
    task_form.select_status("To Review")
    task_form.create_task(title, content)

    driver.get(os.environ["APP_BASE_URL"] + "/#/tasks")

    board_page.is_opened()

    card = board_page.get_card_by_title(title)

    assert card is not None

    column_cards = board_page.get_column_cards("2")

    assert any(
        item.find_element(*board_page.CARD_TITLE).text == title for item in column_cards
    )


def test_filter_by_assignee(browser):
    driver = browser
    authorize(driver)

    driver.get(os.environ["APP_BASE_URL"] + "/#/tasks")

    board_page = TasksBoardPage(driver)
    assert board_page.is_opened()

    expected_assignee = "john@google.com"

    initial_titles = board_page.get_all_card_titles()

    board_page.filter_by_assignee(expected_assignee)
    
    board_page.eventually(
        lambda driver: (
            board_page.get_all_card_titles() != initial_titles
        )
    )

    filtered_titles = [
        card.find_element(*board_page.CARD_TITLE).text.strip()
        for card in board_page.get_all_cards()
    ]

    assert filtered_titles

    for title in filtered_titles:
        board_page.open_card_show(title)

        task_show_page = TaskShowPage(driver)

        actual_assignee = task_show_page.get_assignee_show()

        assert actual_assignee == expected_assignee, (
            f"У задачи '{title}' исполнитель '{actual_assignee}', "
            f"ожидался '{expected_assignee}'"
        )

        driver.back()
        driver.back()

        board_page.wait.until(
            lambda driver: board_page.get_card_by_title(title)
        )


def test_edit_task(browser):
    driver = browser
    authorize(driver)

    driver.get(os.environ["APP_BASE_URL"] + "/#/tasks")

    board_page = TasksBoardPage(driver)
    assert board_page.is_opened()

    original_title = "Task 5"
    new_title = f"Updated task {uuid.uuid4().hex[:8]}"
    
    board_page.open_card_edit(original_title)

    task_form = TaskFormPage(driver)
    assert task_form.is_opened()

    new_content = f"Updated content {uuid.uuid4().hex[:8]}"

    task_form.update_task(
        title=new_title,
        content=new_content,
    )

    updated_card = board_page.get_card_by_title(new_title)

    assert updated_card is not False

    assert board_page._find_card_by_title(original_title) is False


def test_move_task_between_columns(browser):
    driver = browser
    authorize(driver)

    driver.get(os.environ["APP_BASE_URL"] + "/#/tasks")

    board_page = TasksBoardPage(driver)
    board_page.is_opened()

    task_title = "Task 5"

    source_cards = board_page.get_column_cards("1")

    assert any(
        card.find_element(*board_page.CARD_TITLE).text.strip() == task_title
        for card in source_cards
    )

    board_page.drag_card_to_column(task_title, "2")

    board_page.wait.until(
        lambda driver: any(
            card.find_element(*board_page.CARD_TITLE).text.strip() == task_title
            for card in board_page.get_column_cards("2")
        )
    )

    target_cards = board_page.get_column_cards("2")

    assert any(
        card.find_element(*board_page.CARD_TITLE).text.strip() == task_title
        for card in target_cards
    )

    source_cards = board_page.get_column_cards("1")

    assert not any(
        card.find_element(*board_page.CARD_TITLE).text.strip() == task_title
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

    board_page.wait.until(
        lambda driver: (
            board_page.get_all_cards_count() == expected_count
            and not any(
                task_title == card.find_element(*board_page.CARD_TITLE).text.strip()
                for card in board_page.get_all_cards()
            )
        )
    )

    assert board_page.get_all_cards_count() == expected_count

def test_filter_by_label(browser):
    driver = browser
    authorize(driver)

    driver.get(os.environ["APP_BASE_URL"] + "/#/tasks")

    board_page = TasksBoardPage(driver)
    assert board_page.is_opened()

    expected_label = "bug"

    initial_titles = board_page.get_all_card_titles()

    board_page.filter_by_label(expected_label)

    state = {
        "titles": None,
        "stable_count": 0,
    }

    def is_filtered_list_loaded(driver):
        titles = board_page.get_all_card_titles()

        if not titles or titles == initial_titles:
            return False

        if titles == state["titles"]:
            state["stable_count"] += 1
        else:
            state["titles"] = titles
            state["stable_count"] = 0

        return state["stable_count"] >= 3

    board_page.eventually(is_filtered_list_loaded)

    filtered_titles = [
        card.find_element(*board_page.CARD_TITLE).text.strip()
        for card in board_page.get_all_cards()
    ]

    assert filtered_titles, "После фильтрации задач не найдено"

    for title in filtered_titles:
        board_page.open_card_show(title)

        task_show_page = TaskShowPage(driver)
        task_show_page.is_opened()

        board_page.eventually(
            lambda driver: expected_label in task_show_page.get_labels()
        )

        actual_labels = task_show_page.get_labels()

        print(f"Задача: {title}")
        print(f"Метки задачи: {actual_labels}")

        assert expected_label in actual_labels, (
            f"У задачи '{title}' метки {actual_labels}, "
            f"ожидалась метка '{expected_label}'"
        )

        driver.back()
        driver.back()

        board_page.wait.until(
            lambda driver: board_page.get_card_by_title(title)
        )

def test_filter_by_status(browser):
    driver = browser
    authorize(driver)

    driver.get(os.environ["APP_BASE_URL"] + "/#/tasks")

    board_page = TasksBoardPage(driver)
    assert board_page.is_opened()

    status_ids = [
        column.get_attribute("data-rfd-droppable-id")
        for column in driver.find_elements(*TasksBoardPage.COLUMNS)
    ]

    expected_count = len(board_page.get_column_cards("3"))

    board_page.filter_by_status("To Be Fixed")

    def is_filtered(driver):
        for status_id in status_ids:
            actual_count = len(
                board_page.get_column_cards(status_id)
            )

            if status_id == "3":
                if actual_count != expected_count:
                    return False
            elif actual_count != 0:
                return False

        return True

    assert board_page.eventually(is_filtered)


def test_task_details(browser):
    driver = browser
    authorize(driver)

    driver.get(os.environ["APP_BASE_URL"] + "/#/tasks")

    board_page = TasksBoardPage(driver)
    assert board_page.is_opened()

    task_title = "Task 5"
    board_page.open_card_show(task_title)

    task_show_page = TaskShowPage(driver)
    assert task_show_page.is_opened()

    task_id = task_show_page.get_task_id()
    actual_title = task_show_page.get_title()
    actual_content = task_show_page.get_content()
    actual_assignee = task_show_page.get_assignee_edit()

    assert task_id
    assert actual_title == task_title
    assert actual_content
    assert actual_assignee
