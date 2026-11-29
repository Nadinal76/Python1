from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CalcPage:
    URL = "https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html"
    DELAY_INPUT = (By.CSS_SELECTOR, "#delay")
    SCREEN = (By.CSS_SELECTOR, ".screen")

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get(self.URL)

    def set_delay(self, seconds: int):
        delay_field = self.driver.find_element(*self.DELAY_INPUT)
        delay_field.clear()
        delay_field.send_keys(str(seconds))

    def click_button(self, label: str):
        button_locator = (By.XPATH, f"//span[text()='{label}']")
        self.driver.find_element(*button_locator).click()

    def get_result(self, expected_text: str, timeout: int = 50000) -> str:
        wait = WebDriverWait(self.driver, timeout / 1000)
        wait.until(
            EC.text_to_be_present_in_element(self.SCREEN, expected_text)
        )
        return self.driver.find_element(*self.SCREEN).text
