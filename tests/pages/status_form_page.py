
from selenium.webdriver.common.by import By

from tests.pages.form_page import FormPage


class StatusFormPage(FormPage):
    NAME_INPUT = (By.NAME, "name")
    SLUG_INPUT = (By.NAME, "slug")

    FIELD_LOCATORS = {
        "name": NAME_INPUT,
        "slug": SLUG_INPUT,
    }

    def create_status(self, name, slug):
        self.fill(
            name=name,
            slug=slug,
        )
        self.save()

    def update_status(self, name, slug):
        self.fill(
            name=name,
            slug=slug,
        )
        self.save()

    def get_status_data(self):
        return {
            "name": self.visible(
                self.NAME_INPUT
            ).get_attribute("value"),
            "slug": self.visible(
                self.SLUG_INPUT
            ).get_attribute("value"),
        }
