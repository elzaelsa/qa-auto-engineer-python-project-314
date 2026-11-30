from selenium.webdriver.common.by import By

from tests.pages.list_page import ListPage


class UsersPage(ListPage):
    USERS_TABLE = (
        By.CSS_SELECTOR,
        "table.RaDatagrid-table",
    )

    USER_ROWS = ListPage.ROWS

    EMAIL_CELLS = (
        By.CSS_SELECTOR,
        "td.column-email",
    )
    FIRST_NAME_CELLS = (
        By.CSS_SELECTOR,
        "td.column-firstName",
    )
    LAST_NAME_CELLS = (
        By.CSS_SELECTOR,
        "td.column-lastName",
    )

    ROW_CHECKBOX = (
        By.CSS_SELECTOR,
        'span[aria-label="Select this row"]',
    )

    ITEM_KEY = "email"

    def is_opened(self):
        return self.visible(self.USERS_TABLE)

    def get_user_data(self, row):
        return {
            "email": row.find_element(*self.EMAIL_CELLS).text.strip(),
            "first_name": row.find_element(
                *self.FIRST_NAME_CELLS
            ).text.strip(),
            "last_name": row.find_element(
                *self.LAST_NAME_CELLS
            ).text.strip(),
        }

    def get_item_data(self, row):
        return self.get_user_data(row)

    def get_users_count(self):
        return self.get_count()

    def find_user_by_email(self, email):
        return self.get_user_data(self.get_item(email))

    def open_user_by_email(self, email):
        self.open_item(email)

    def select_user_by_email(self, email):
        self.select_item(email)

    def delete_selected_users(self):
        self.delete_selected()

    def is_user_absent(self, email):
        return self.is_item_absent(email)

    def select_all_users(self):
        self.select_all()