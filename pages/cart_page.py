from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CartPage:
    ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    CHECKOUT = (By.ID, "checkout")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def item_name(self):
        return self.wait.until(EC.visibility_of_element_located(self.ITEM_NAME)).text

    def checkout(self):
        self.wait.until(EC.element_to_be_clickable(self.CHECKOUT)).click()
