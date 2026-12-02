from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


from tests.pages.base_page import BasePage

class TaskShowPage(BasePage):
    TITLE = (By.ID, "react-admin-title")

    ID = (
        By.CSS_SELECTOR,
        "span.ra-field-id .MuiTypography-body2",
    )
    CREATED_AT = (
        By.CSS_SELECTOR,
        "span.ra-field-createdAt .MuiTypography-body2",
    )
    ASSIGNEE_EDIT = (
        By.CSS_SELECTOR,
        ".RaReferenceField-link",
    )
    FIELDS = (
        By.CSS_SELECTOR,
        ".RaSimpleShowLayout-stack > span",
    )
    LABELS = (
        By.CSS_SELECTOR,
        ".RaSingleFieldList-link",
    )

    ASSIGNEE_SHOW = (
    By.CSS_SELECTOR,
    ".RaReferenceField-root a",
    )

    def is_opened(self):
        return self.wait.until(EC.visibility_of_element_located(self.TITLE))

    def get_task_id(self):
        return self.wait.until(EC.visibility_of_element_located(self.ID)).text

    def get_assignee_edit(self):
        return self.wait.until(EC.visibility_of_element_located(self.ASSIGNEE_EDIT)).text

    def get_title(self):
        fields = self.wait.until(EC.visibility_of_all_elements_located(self.FIELDS))
        return fields[1].text

    def get_content(self):
        fields = self.wait.until(EC.visibility_of_all_elements_located(self.FIELDS))
        return fields[2].text

    def get_labels(self):
        labels = self.eventually(
            lambda driver: driver.find_elements(*self.LABELS)
    )

        return [label.text.strip() for label in labels]
     #   labels = self.driver.find_elements(*self.LABELS)
      #  return [label.text.strip() for label in labels]


    
    def get_assignee_show(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.ASSIGNEE_SHOW)
        ).text.strip()
