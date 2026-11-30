from selenium.webdriver.common.by import By

from tests.pages.list_page import ListPage


class LabelsPage(ListPage):
    PATH = "/#/labels"

    LABELS_TABLE = (
        By.CSS_SELECTOR,
        "table.RaDatagrid-table",
    )

    STATUS_ROWS = ListPage.ROWS

    NAME_CELLS = (
        By.CSS_SELECTOR,
        "td.column-name",
    )

    ITEM_KEY = "name"

    def is_opened(self):
        return self.visible(self.LABELS_TABLE)

    def get_label_data(self, row):
        return {
            "name": row.find_element(*self.NAME_CELLS).text.strip()
        }

    def get_item_data(self, row):
        return self.get_label_data(row)

    def get_labels_count(self):
        return self.get_count()

    def open_label(self, name):
        self.open_item(name)

    def select_label(self, name):
        self.select_item(name)

    def select_all_labels(self):
        self.select_all()

    def delete_selected_labels(self):
        self.delete_selected()