import allure
from playwright.sync_api import Page, expect


class InventoryPage:
    """Page Object для страницы каталога товаров Swag Labs."""

    def __init__(self, page: Page) -> None:
        """Инициализирует страницу каталога и её локаторы.

        Args:
            page (Page): Экземпляр страницы Playwright.

        Returns:
            None: Метод ничего не возвращает.
        """
        self.page = page
        self.container = page.locator("[data-test='inventory-container']")
        self.cart_link = page.locator(".shopping_cart_link")

    @allure.step("Дождаться загрузки страницы каталога")
    def wait_for_load(self) -> None:
        """Ожидает отображения контейнера с товарами.

        Returns:
            None: Метод ничего не возвращает.
        """
        expect(self.container).to_be_visible()

    @allure.step("Добавить товар '{item_id}' в корзину")
    def add_item_to_cart(self, item_id: str) -> None:
        """Нажимает кнопку добавления товара в корзину по его id.

        Args:
            item_id (str): Значение HTML-атрибута id кнопки товара.

        Returns:
            None: Метод ничего не возвращает.
        """
        self.page.locator(f"#{item_id}").click()

    @allure.step("Перейти в корзину")
    def go_to_cart(self) -> None:
        """Открывает страницу корзины по клику на иконку.

        Returns:
            None: Метод ничего не возвращает.
        """
        self.cart_link.click()
