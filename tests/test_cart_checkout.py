from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def test_add_product_and_complete_checkout(driver):
    login = LoginPage(driver)
    login.open()
    login.login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    assert inventory.title() == "Products"
    inventory.add_backpack_to_cart()
    assert inventory.cart_count() == "1"
    inventory.open_cart()

    cart = CartPage(driver)
    assert cart.item_name() == "Sauce Labs Backpack"
    cart.checkout()

    checkout = CheckoutPage(driver)
    checkout.enter_customer_details("Test", "User", "411001")
    checkout.finish_order()
    assert checkout.confirmation() == "Thank you for your order!"
