from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from tests.pages.base_page import BasePage


class TasksBoardPage(BasePage):
    PATH = "/#/tasks"

    DRAFT = "1"
    TO_REVIEW = "2"

    COLUMNS = (
        By.CSS_SELECTOR,
        "[data-rfd-droppable-id]",
    )
    CARDS = (
        By.CSS_SELECTOR,
        "[data-rfd-draggable-id]",
    )
    CARD_TITLE = (
        By.CSS_SELECTOR,
        ".MuiTypography-h5",
    )

    ASSIGNEE_FILTER = (
        By.CSS_SELECTOR,
        'div[data-source="assignee_id"] [role="combobox"]',
    )
    STATUS_FILTER = (
        By.CSS_SELECTOR,
        'div[data-source="status_id"] [role="combobox"]',
    )
    LABEL_FILTER = (
        By.CSS_SELECTOR,
        'div[data-source="label_id"] [role="combobox"]',
    )

    CLEAR_FILTER_OPTION = (
        By.CSS_SELECTOR,
        '[role="option"][aria-label="Clear value"]',
    )

    DRAG_START_PAUSE = 0.5
    DRAG_MOVE_PAUSE = 0.3
    DRAG_TARGET_PAUSE = 1

    def is_opened(self):
        return self.visible(self.TITLE)

    def get_columns_count(self):
        self.eventually(lambda driver: len(driver.find_elements(*self.COLUMNS)) > 0)
        return len(self.driver.find_elements(*self.COLUMNS))

    def get_all_cards(self):
        return self.driver.find_elements(*self.CARDS)

    def get_all_cards_count(self):
        return len(self.get_all_cards())

    def open_create_form(self):
        self.click(self.CREATE_BUTTON)

    def get_column(self, status_id):
        locator = (
            By.CSS_SELECTOR,
            f'[data-rfd-droppable-id="{status_id}"]',
        )
        return self.visible(locator)

    def get_column_cards(self, status_id):
        column = self.get_column(status_id)
        return column.find_elements(*self.CARDS)

    def _find_card_by_title(self, title):
        for card in self.get_all_cards():
            card_title = card.find_element(*self.CARD_TITLE).text.strip()

            if card_title == title:
                return card

        return False

    def get_card_by_title(self, title):
        return self.eventually(lambda driver: self._find_card_by_title(title))

    def select_filter_option(self, filter_locator, option_name):
        self.select_option(filter_locator, option_name)

    def filter_by_assignee(self, email):
        self.select_filter_option(
            self.ASSIGNEE_FILTER,
            email,
        )

    def filter_by_status(self, status):
        self.select_filter_option(
            self.STATUS_FILTER,
            status,
        )

    def filter_by_label(self, label):
        self.select_filter_option(
            self.LABEL_FILTER,
            label,
        )

    def clear_filter(self, filter_locator):
        self.click(filter_locator)
        self.click(self.CLEAR_FILTER_OPTION)

        self.eventually(
            lambda driver: (
                not driver.find_elements(
                    By.CSS_SELECTOR,
                    '[role="listbox"]',
                )
            )
        )

    def open_card_edit(self, title):
        card = self.get_card_by_title(title)

        edit_link = card.find_element(
            By.CSS_SELECTOR,
            'a[aria-label="Edit"]',
        )
        edit_link.click()

    def drag_card_to_column(self, title, target_status_id):
        card = self.get_card_by_title(title)
        target_column = self.get_column(target_status_id)

        column_size = target_column.size

        offset_x = column_size["width"] // 2
        offset_y = column_size["height"] // 2 - 20

        actions = ActionChains(self.driver)

        actions.move_to_element_with_offset(card, 20, 20)
        actions.pause(self.DRAG_START_PAUSE)
        actions.click_and_hold()
        actions.pause(self.DRAG_START_PAUSE)

        actions.move_by_offset(0, 15)
        actions.pause(self.DRAG_MOVE_PAUSE)
        actions.move_by_offset(0, 25)
        actions.pause(self.DRAG_MOVE_PAUSE)

        actions.move_to_element_with_offset(
            target_column,
            offset_x,
            offset_y,
        )
        actions.pause(self.DRAG_TARGET_PAUSE)
        actions.release()
        actions.perform()

    def get_all_card_titles(self):
        return {
            card.find_element(*self.CARD_TITLE).text.strip()
            for card in self.get_all_cards()
        }
    
    def get_assignee(self):
        return self.visible(self.ASSIGNEE_SELECT).get_attribute("value").strip()
    

    def open_card_show(self, title):
        self.open_card_edit(title)

        show_button = self.visible(
            (By.CSS_SELECTOR, 'a[aria-label="Show"]')
        )
        show_button.click()

    def get_labels(self):
        labels = self.wait.until(
            EC.visibility_of_all_elements_located(self.LABELS)
        )
        return [label.text.strip() for label in labels]