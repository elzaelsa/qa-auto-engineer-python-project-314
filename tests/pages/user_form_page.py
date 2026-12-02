
from selenium.webdriver.common.by import By

from tests.pages.form_page import FormPage


class UserFormPage(FormPage):
    EMAIL_INPUT = (By.NAME, "email")
    FIRST_NAME_INPUT = (By.NAME, "firstName")
    LAST_NAME_INPUT = (By.NAME, "lastName")

    FIELD_LOCATORS = {
        "email": EMAIL_INPUT,
        "first_name": FIRST_NAME_INPUT,
        "last_name": LAST_NAME_INPUT,
    }

    def create_user(self, email, first_name, last_name):
        self.fill(
            email=email,
            first_name=first_name,
            last_name=last_name,
        )
        self.save()

    def update_user(self, email, first_name, last_name):
        self.fill(
            email=email,
            first_name=first_name,
            last_name=last_name,
        )
        self.save()

    def get_user_data(self):
        return {
            "email": self.visible(self.EMAIL_INPUT).get_attribute("value"),
            "first_name": self.visible(
                self.FIRST_NAME_INPUT
            ).get_attribute("value"),
            "last_name": self.visible(
                self.LAST_NAME_INPUT
            ).get_attribute("value"),
        }

    def get_email(self):
        return self.visible(self.EMAIL_INPUT).get_attribute("value")

    def is_email_valid(self):
        email_input = self.visible(self.EMAIL_INPUT)
        return self.driver.execute_script(
            "return arguments[0].checkValidity();",
            email_input,
        )

    def delete_user(self):
        self.delete()
        self.visible((By.CSS_SELECTOR, "table.RaDatagrid-table"))
