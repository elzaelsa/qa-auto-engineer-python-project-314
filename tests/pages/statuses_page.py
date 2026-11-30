from selenium.webdriver.common.by import By

from tests.pages.list_page import ListPage


class StatusesPage(ListPage):
    STATUSES_TABLE = (
        By.CSS_SELECTOR,
        "table.RaDatagrid-table",
    )

    STATUS_ROWS = ListPage.ROWS

    NAME_CELLS = (
        By.CSS_SELECTOR,
        "td.column-name",
    )
    SLUG_CELLS = (
        By.CSS_SELECTOR,
        "td.column-slug",
    )

    ITEM_KEY = "name"
    ITEM_CLICK_TARGET = NAME_CELLS

    def is_opened(self):
        return self.visible(self.STATUSES_TABLE)

    def get_status_data(self, row):
        return {
            "name": row.find_element(*self.NAME_CELLS).text.strip(),
            "slug": row.find_element(*self.SLUG_CELLS).text.strip(),
        }

    def get_item_data(self, row):
        return self.get_status_data(row)

    def get_statuses_count(self):
        return self.get_count()

    def open_status(self, name):
        self.open_item(name)

    def select_status(self, name):
        self.select_item(name)

    def select_all_statuses(self):
        self.select_all()

    def delete_selected_statuses(self):
        self.delete_selected()
