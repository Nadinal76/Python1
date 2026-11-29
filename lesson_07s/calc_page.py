from selenium.webdriver.common.by import By


class FormPage:
    URL = "https://bonigarcia.dev"

    FIELDS = {
        "first_name": (By.NAME, "first-name"),
        "last_name": (By.NAME, "last-name"),
        "address": (By.NAME, "address"),
        "email": (By.NAME, "e-mail"),
        "phone": (By.NAME, "phone"),
        "zip_code": (By.NAME, "zip-code"),
        "city": (By.NAME, "city"),
        "country": (By.NAME, "country"),
        "job_position": (By.NAME, "job-position"),
        "company": (By.NAME, "company"),
    }
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get(self.URL)

    def fill_form(self, data: dict):
        for field_name, value in data.items():
            if value:
                locator = self.FIELDS[field_name]
                self.driver.find_element(*locator).send_keys(value)

    def submit(self):
        self.driver.find_element(*self.SUBMIT_BUTTON).click()

    def get_field_bg_color(self, field_id: str) -> str:
        element = self.driver.find_element(By.ID, field_id)
        return element.value_of_css_property("background-color")
