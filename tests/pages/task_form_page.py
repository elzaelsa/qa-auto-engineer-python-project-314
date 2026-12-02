from selenium.webdriver.common.by import By

from tests.pages.form_page import FormPage


class TaskFormPage(FormPage):
    TITLE_INPUT = (By.NAME, "title")
    CONTENT_INPUT = (By.NAME, "content")

    ASSIGNEE_SELECT = (
        By.CSS_SELECTOR,
        ".ra-input-assignee_id [role='combobox']",
    )
    STATUS_SELECT = (
        By.CSS_SELECTOR,
        ".ra-input-status_id [role='combobox']",
    )
    LABEL_SELECT = (
        By.CSS_SELECTOR,
        ".ra-input-label_id [role='combobox']",
    )

    LABEL_CONTAINER = (
        By.CSS_SELECTOR,
        ".ra-input-label_id",
    )

    FIELD_LOCATORS = {
        "title": TITLE_INPUT,
        "content": CONTENT_INPUT,
    }

    def create_task(self, title, content=None):
        fields = {"title": title}

        if content is not None:
            fields["content"] = content

        self.fill(**fields)
        self.save()

    def update_task(self, title=None, content=None):
        fields = {}

        if title is not None:
            fields["title"] = title

        if content is not None:
            fields["content"] = content

        self.fill(**fields)
        self.save()

    def select_assignee(self, email):
        self.select_option(self.ASSIGNEE_SELECT, email)

    def select_status(self, status):
        self.select_option(self.STATUS_SELECT, status)

    def select_labels(self, label):
        self.click(self.LABEL_SELECT)

        option = (
            By.XPATH,
            f"//*[@role='option' and normalize-space(.)='{label}']",
        )

        element = self.visible(option)

        self.driver.execute_script(
            "arguments[0].click();",
            element,
        )

        self.eventually(
            lambda driver: label in driver.find_element(*self.LABEL_CONTAINER).text
        )

    def get_assignee(self):
        locator = (
            By.CSS_SELECTOR,
            ".ra-input-assignee_id [class*='singleValue']",
        )

        return self.visible(locator).text.strip()