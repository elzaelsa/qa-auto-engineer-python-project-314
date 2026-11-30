from selenium.webdriver.common.by import By

from tests.pages.base_page import BasePage


class ListPage(BasePage):
    TABLE_BODY = (
        By.CSS_SELECTOR,
        "tbody.datagrid-body",
    )
    ROWS = (
        By.CSS_SELECTOR,
        "tbody.datagrid-body tr",
    )
    SELECT_ALL = (
        By.CSS_SELECTOR,
        "span.select-all",
    )
    BULK_ACTIONS_TOOLBAR = (
        By.CSS_SELECTOR,
        'div[data-test="bulk-actions-toolbar"]',
    )
    BULK_DELETE_BUTTON = (
        By.CSS_SELECTOR,
        '[data-test="bulk-actions-toolbar"] button[aria-label="Delete"]',
    )
    ROW_CHECKBOX = (
        By.CSS_SELECTOR,
        "span.select-item",
    )

    ITEM_KEY = None
    ITEM_CLICK_TARGET = None

    def wait_for_rows(self):
        self.visible(self.TABLE_BODY)
        return self.driver.find_elements(*self.ROWS)

    def get_count(self):
        return len(self.driver.find_elements(*self.ROWS))

    def get_item_data(self, row):
        raise NotImplementedError

    def get_item(self, key):
        def find_row(driver):
            rows = driver.find_elements(*self.ROWS)

            for row in rows:
                data = self.get_item_data(row)

                if data.get(self.ITEM_KEY) == key:
                    return row

            return False

        return self.eventually(find_row)

    def has_item(self, key):
        self.wait_for_rows()

        return any(
            self.get_item_data(row).get(self.ITEM_KEY) == key
            for row in self.driver.find_elements(*self.ROWS)
        )

    def is_item_absent(self, key):
        self.visible(self.TABLE_BODY)

        return self.eventually(
            lambda driver: (
                not any(
                    self.get_item_data(row).get(self.ITEM_KEY) == key
                    for row in driver.find_elements(*self.ROWS)
                )
            )
        )

    def open_create_form(self):
        self.click(self.CREATE_BUTTON)

    def open_item(self, key):
        row = self.get_item(key)

        if self.ITEM_CLICK_TARGET:
            row.find_element(*self.ITEM_CLICK_TARGET).click()
        else:
            row.click()

    def select_item(self, key):
        row = self.get_item(key)
        row.find_element(*self.ROW_CHECKBOX).click()

    def select_all(self):
        self.click(self.SELECT_ALL)

        self.eventually(
            lambda driver: (
                len(
                    driver.find_elements(
                        By.CSS_SELECTOR,
                        'tbody.datagrid-body input[type="checkbox"]:checked',
                    )
                )
                == self.get_count()
            )
        )

    def delete_selected(self):
        self.click(self.BULK_DELETE_BUTTON)
