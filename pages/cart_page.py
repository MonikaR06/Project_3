
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CartPage(BasePage):

    # Locators
    CART_TITLE = (By.CLASS_NAME, "title")

    CART_ITEMS = (By.CLASS_NAME, "cart_item")

    PRODUCT_NAME = (By.CLASS_NAME, "inventory_item_name")

    PRODUCT_PRICE = (By.CLASS_NAME, "inventory_item_price")

    PRODUCT_QUANTITY = (By.CLASS_NAME, "cart_quantity")

    CHECKOUT_BUTTON = (By.ID, "checkout")

    CONTINUE_SHOPPING = (By.ID, "continue-shopping")

    # Get products from cart
    def get_cart_products(self):

        # Wait until cart page is loaded
        self.wait.until(
            EC.visibility_of_element_located(self.CART_TITLE)
        )

        # Wait briefly for cart items if they are present.
        # An empty cart is also a valid result.
        self.wait.until(
            lambda driver: (
                len(driver.find_elements(*self.CART_ITEMS)) > 0
                or driver.find_element(*self.CART_TITLE).text == "Your Cart"
            )
        )

        cart_items = self.driver.find_elements(
            *self.CART_ITEMS
        )

        products = []

        for item in cart_items:

            name = item.find_element(
                *self.PRODUCT_NAME
            ).text

            price_text = item.find_element(
                *self.PRODUCT_PRICE
            ).text

            quantity = item.find_element(
                *self.PRODUCT_QUANTITY
            ).text

            products.append({
                "name": name,
                "price": float(price_text.replace("$", "")),
                "quantity": int(quantity)
            })

        return products

    # Click checkout
    def click_checkout(self):

        self.click(self.CHECKOUT_BUTTON)

    # Continue shopping
    def continue_shopping(self):

        self.click(self.CONTINUE_SHOPPING)
