from lesson_07s.login_page import LoginPage
from lesson_07s.inventory_page import InventoryPage
from lesson_07s.cart_page import CartPage
from lesson_07s.checkout_page import CheckoutPage


def test_shop_total_price(firefox_driver):
    login_page = LoginPage(firefox_driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(firefox_driver)
    inventory_page.add_item_to_cart("sauce-labs-backpack")
    inventory_page.add_item_to_cart("sauce-labs-bolt-t-shirt")
    inventory_page.add_item_to_cart("sauce-labs-onesie")
    inventory_page.go_to_cart()

    cart_page = CartPage(firefox_driver)
    cart_items = cart_page.get_cart_items()
    assert len(cart_items) == 3
    cart_page.click_checkout()

    checkout_page = CheckoutPage(firefox_driver)
    checkout_page.fill_shipping_info("Сергей", "Давыдов", "656000")

    total = checkout_page.get_total_price()
    assert total == "Total: $58.29"
