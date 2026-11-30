
from selenium.webdriver.common.by import By

from tests.pages.form_page import FormPage


class LabelFormPage(FormPage):
    NAME_INPUT = (By.NAME, "name")

    FIELD_LOCATORS = {
        "name": NAME_INPUT,
    }

    def create_label(self, name):
        self.fill(name=name)
        self.save()

    def update_label(self, name):
        self.fill(name=name)
        self.save()

    def get_label_name(self):
        return self.visible(
            self.NAME_INPUT
        ).get_attribute("value")
