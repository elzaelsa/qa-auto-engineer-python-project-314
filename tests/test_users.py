
import os
from uuid import uuid4

from tests.helpers import authorize
from tests.pages.users_page import UsersPage
from tests.pages.user_form_page import UserFormPage


def test_users_list(browser):
    driver = browser
    authorize(driver)

    driver.get(os.environ["APP_BASE_URL"] + "/#/users")

    users_page = UsersPage(driver)
    assert users_page.is_opened()

    assert users_page.get_users_count() == 8

    first_user = users_page.get_user_data(
        driver.find_elements(*UsersPage.USER_ROWS)[0]
    )

    assert first_user["email"]
    assert first_user["first_name"]
    assert first_user["last_name"]


def test_create_user(browser):
    driver = browser
    authorize(driver)

    email = "newuser@example.com"
    first_name = "New"
    last_name = "User"

    driver.get(os.environ["APP_BASE_URL"] + "/#/users")

    users_page = UsersPage(driver)
    assert users_page.is_opened()

    users_page.open_create_form()

    user_form = UserFormPage(driver)
    assert user_form.is_opened()

    user_form.create_user(email, first_name, last_name)

    # После создания открывается страница редактирования
    assert user_form.is_opened()
    assert user_form.get_email() == email

    # Возвращаемся к списку пользователей
    driver.get(os.environ["APP_BASE_URL"] + "/#/users")

    users_page = UsersPage(driver)
    assert users_page.is_opened()

    user = users_page.find_user_by_email(email)

    assert user is not None
    assert user["first_name"] == first_name
    assert user["last_name"] == last_name


def test_edit_user(browser):
    driver = browser
    authorize(driver)

    email = f"edit_{uuid4().hex[:8]}@example.com"

    # Создаём пользователя для проверки редактирования
    driver.get(os.environ["APP_BASE_URL"] + "/#/users")

    users_page = UsersPage(driver)
    users_page.is_opened()
    users_page.open_create_form()

    user_form = UserFormPage(driver)
    assert user_form.is_opened()

    user_form.create_user(email, "Old", "Name")

    # После создания открывается страница редактирования
    assert user_form.is_opened()

    # Изменяем данные
    user_form.update_user(email, "New", "Name")

    # Возвращаемся к списку пользователей
    driver.get(os.environ["APP_BASE_URL"] + "/#/users")

    users_page = UsersPage(driver)
    assert users_page.is_opened()

    user = users_page.find_user_by_email(email)

    assert user is not None
    assert user["first_name"] == "New"
    assert user["last_name"] == "Name"


def test_delete_user(browser):
    driver = browser
    authorize(driver)

    email = f"delete_{uuid4().hex[:8]}@example.com"

    # Создаём пользователя
    driver.get(os.environ["APP_BASE_URL"] + "/#/users")

    users_page = UsersPage(driver)
    users_page.is_opened()
    users_page.open_create_form()

    user_form = UserFormPage(driver)
    assert user_form.is_opened()

    user_form.create_user(email, "Delete", "Test")

    # После создания открывается страница редактирования
    assert user_form.is_opened()

    # Удаляем пользователя
    user_form.delete_user()

    # Проверяем, что вернулись к списку
    assert users_page.is_opened()

    # Проверяем, что пользователя больше нет
    assert users_page.is_user_absent(email)


def test_bulk_delete_users(browser):
    driver = browser
    authorize(driver)

    driver.get(os.environ["APP_BASE_URL"] + "/#/users")

    users_page = UsersPage(driver)
    users_page.is_opened()

    users_page.select_all_users()
    users_page.delete_selected_users()

    users_page.wait.until(
        lambda driver: len(
            driver.find_elements(*UsersPage.USER_ROWS)
        ) == 0
    )

    assert users_page.get_users_count() == 0
