import allure
from playwright.sync_api import Page


class LoginPage:
    """Page Object для страницы авторизации Swag Labs."""

    def __init__(self, page: Page) -> None:
        """Инициализирует страницу авторизации и её локаторы.

        Args:
            page (Page): Экземпляр страницы Playwright.

        Returns:
            None: Метод ничего не возвращает.
        """
        self.page = page
        self.url = "https://saucedemo.com"
        self.username_input = page.locator("#user-name")
        self.password_input = page.locator("#password")
        self.login_button = page.locator("#login-button")

    @allure.step("Открыть страницу авторизации")
    def open(self) -> None:
        """Открывает URL страницы авторизации.

        Returns:
            None: Метод ничего не возвращает.
        """
        self.page.goto(self.url)

    @allure.step("Ввести имя пользователя: {username}")
    def enter_username(self, username: str) -> None:
        """Заполняет поле имени пользователя.

        Args:
            username (str): Логин пользователя.

        Returns:
            None: Метод ничего не возвращает.
        """
        self.username_input.fill(username)

    @allure.step("Ввести пароль")
    def enter_password(self, password: str) -> None:
        """Заполняет поле пароля.

        Args:
            password (str): Пароль пользователя.

        Returns:
            None: Метод ничего не возвращает.
        """
        self.password_input.fill(password)

    @allure.step("Нажать кнопку входа")
    def click_login(self) -> None:
        """Нажимает кнопку авторизации.

        Returns:
            None: Метод ничего не возвращает.
        """
        self.login_button.click()

    @allure.step("Авторизоваться под пользователем {username}")
    def login(self, username: str, password: str) -> None:
        """Выполняет полный сценарий входа в систему.

        Args:
            username (str): Логин пользователя.
            password (str): Пароль пользователя.

        Returns:
            None: Метод ничего не возвращает.
        """
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
