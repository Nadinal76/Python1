import allure
from playwright.sync_api import Page

from cart_page import CartPage
from inventory_page import InventoryPage
from login_page import LoginPage


@allure.title("Добавление товара в корзину после авторизации")
@allure.description(
    "Проверяет вход под standard_user, добавление рюкзака "
    "в корзину и отображение товара на странице корзины."
)
@allure.feature("Корзина")
@allure.severity(allure.severity_level.CRITICAL)
def test_add_item_to_cart(page: Page) -> None:
    """Проверяет добавление одного товара в корзину."""
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    cart_page = CartPage(page)

    with allure.step("Открыть сайт и авторизоваться"):
        login_page.open()
        login_page.login("standard_user", "secret_sauce")
        inventory_page.wait_for_load()

    with allure.step("Добавить рюкзак и перейти в корзину"):
        inventory_page.add_item_to_cart("add-to-cart-sauce-labs-backpack")
        inventory_page.go_to_cart()

    with allure.step("Проверить, что товар появился в корзине"):
        items = cart_page.get_cart_items()
        assert "Sauce Labs Backpack" in items


@allure.title("Переход к оформлению заказа из корзины")
@allure.description(
    "Проверяет, что после добавления товара и нажатия Checkout "
    "открывается первый шаг оформления заказа."
)
@allure.feature("Оформление заказа")
@allure.severity(allure.severity_level.NORMAL)
def test_go_to_checkout(page: Page) -> None:
    """Проверяет переход из корзины на страницу оформления заказа."""
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    cart_page = CartPage(page)

    with allure.step("Авторизоваться и добавить товар в корзину"):
        login_page.open()
        login_page.login("standard_user", "secret_sauce")
        inventory_page.wait_for_load()
        inventory_page.add_item_to_cart("add-to-cart-sauce-labs-bike-light")
        inventory_page.go_to_cart()

    with allure.step("Нажать кнопку Checkout"):
        cart_page.click_checkout()

    with allure.step("Проверить переход на checkout-step-one.html"):
        assert "checkout-step-one.html" in page.url
