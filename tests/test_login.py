from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_login_with_valid_credentials(driver):
    login = LoginPage(driver)
    login.open()
    login.login("standard_user", "secret_sauce")
    assert InventoryPage(driver).title() == "Products"


def test_login_with_invalid_password_shows_error(driver):
    login = LoginPage(driver)
    login.open()
    login.login("standard_user", "wrong_password")
    assert "Username and password do not match" in login.error_message()
