import os
from uuid import uuid4

from tests.helpers import authorize
from tests.pages.user_form_page import UserFormPage
from tests.pages.users_page import UsersPage


def test_users_list(browser):
    driver = browser
    authorize(driver)

    driver.get(os.environ["APP_BASE_URL"] + "/#/users")

    users_page = UsersPage(driver)
    assert users_page.is_opened()

    assert users_page.get_users_count() == 8

    first_user = users_page.get_user_data(driver.find_elements(*UsersPage.USER_ROWS)[0])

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

    driver.get(os.environ["APP_BASE_URL"] + "/#/users")

    users_page = UsersPage(driver)
    users_page.is_opened()
    users_page.open_create_form()

    user_form = UserFormPage(driver)
    assert user_form.is_opened()

    user_form.create_user(email, "Old", "Name")

    assert user_form.is_opened()
    assert user_form.get_user_data() == {
        "email": email,
        "first_name": "Old",
        "last_name": "Name",
    }
    assert user_form.is_email_valid()

    user_form.update_user(email, "New", "Name")

    driver.get(os.environ["APP_BASE_URL"] + "/#/users")

    users_page = UsersPage(driver)
    assert users_page.is_opened()

    user = users_page.find_user_by_email(email)

    assert user is not None
    assert user["first_name"] == "New"
    assert user["last_name"] == "Name"


def test_edit_user_invalid_email(browser):
    driver = browser
    authorize(driver)

    driver.get(os.environ["APP_BASE_URL"] + "/#/users")

    users_page = UsersPage(driver)
    assert users_page.is_opened()

    first_row = driver.find_elements(*UsersPage.USER_ROWS)[0]
    original_user = users_page.get_user_data(first_row)

    email = original_user["email"]

    users_page.open_user_by_email(email)

    user_form = UserFormPage(driver)
    assert user_form.is_opened()

    assert user_form.get_user_data() == original_user

    user_form.update_user("invalid-email", "Changed", "Surname")

    driver.get(os.environ["APP_BASE_URL"] + "/#/users")

    users_page = UsersPage(driver)
    assert users_page.is_opened()

    updated_user = users_page.find_user_by_email(email)

    assert updated_user == original_user

    assert not users_page.has_item("invalid-email")

def test_delete_user(browser):
    driver = browser
    authorize(driver)

    driver.get(os.environ["APP_BASE_URL"] + "/#/users")

    users_page = UsersPage(driver)
    assert users_page.is_opened()

    first_row = driver.find_elements(*UsersPage.USER_ROWS)[0]
    user = users_page.get_user_data(first_row)
    email = user["email"]

    users_page.open_user_by_email(email)

    user_form = UserFormPage(driver)
    assert user_form.is_opened()
    assert user_form.get_email() == email

    user_form.delete_user()

    users_page = UsersPage(driver)
    assert users_page.is_opened()

    rows = driver.find_elements(*UsersPage.USER_ROWS)

    assert all(
        users_page.get_user_data(row)["email"] != email
        for row in rows
    )