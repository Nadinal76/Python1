import allure
from playwright.sync_api import Page


class CartPage:
    """Page Object для страницы корзины Swag Labs."""

    def __init__(self, page: Page) -> None:
        """Инициализирует страницу корзины и её локаторы.

        Args:
            page (Page): Экземпляр страницы Playwright.

        Returns:
            None: Метод ничего не возвращает.
        """
        self.page = page
        self.checkout_button = page.locator("#checkout")
        self.cart_items = page.locator(".inventory_item_name")

    @allure.step("Получить список названий товаров в корзине")
    def get_cart_items(self) -> list[str]:
        """Возвращает названия всех товаров, добавленных в корзину.

        Returns:
            list[str]: Список названий товаров.
        """
        return self.cart_items.all_text_contents()

    @allure.step("Нажать кнопку оформления заказа (Checkout)")
    def click_checkout(self) -> None:
        """Переходит к оформлению заказа.

        Returns:
            None: Метод ничего не возвращает.
        """
        self.checkout_button.click()
