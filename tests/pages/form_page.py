from tests.pages.base_page import BasePage


class FormPage(BasePage):
    FIELD_LOCATORS = {}

    def is_opened(self):
        first_field = next(iter(self.FIELD_LOCATORS.values()))
        return self.visible(first_field)

    def fill(self, **fields):
        for name, value in fields.items():
            locator = self.FIELD_LOCATORS.get(name)

            if locator is None:
                raise ValueError(
                    f"Неизвестное поле формы: {name}"
                )

            self.fill_field(locator, str(value))

        return self

    def save(self):
        self.click(self.SAVE_BUTTON)

    def delete(self):
        self.click(self.DELETE_BUTTON)