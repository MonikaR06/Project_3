
import random

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class InventoryPage(BasePage):

    # Locators
    PAGE_TITLE = (By.CLASS_NAME, "title")
    PRODUCT_ITEMS = (By.CLASS_NAME, "inventory_item")
    PRODUCT_NAME = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_PRICE = (By.CLASS_NAME, "inventory_item_price")
    ADD_TO_CART = (By.CSS_SELECTOR, "button.btn_inventory")
    CART_ICON = (By.CLASS_NAME, "shopping_cart_link")
    CART_COUNT = (By.CLASS_NAME, "shopping_cart_badge")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_BUTTON = (By.ID, "logout_sidebar_link")
    RESET_BUTTON = (By.ID, "reset_sidebar_link")

    def wait_for_inventory_page(self):

        self.is_visible(self.PAGE_TITLE)

        return self

    # Fetch all products and their prices
    def get_all_products(self):

        product_cards = self.find_elements(self.PRODUCT_ITEMS)

        products = []

        for card in product_cards:

            name = card.find_element(
                *self.PRODUCT_NAME
            ).text

            price_text = card.find_element(
                *self.PRODUCT_PRICE
            ).text

            price = float(price_text.replace("$", ""))

            products.append({
                "name": name,
                "price": price
            })

        return products

    # Select random products
    def select_random_products(self, count=4):

        products = self.get_all_products()

        selected_products = random.sample(
            products, count
        )

        return selected_products

    # Add products using their names
    def add_products_to_cart(self, selected_products):

        for product in selected_products:

            product_name = product["name"]

            product_locator = (
                By.XPATH,
                "//div[@class='inventory_item']"
                f"[.//div[text()='{product_name}']]"
                "//button"
            )

            self.click(product_locator)

    # Get cart count
    def get_cart_count(self):

        badges = self.driver.find_elements(
            *self.CART_COUNT
        )

        if badges:
            return int(badges[0].text)

        return 0

    # Navigate to cart
    def open_cart(self):

        self.click(self.CART_ICON)

    # Sorting functionality
    def sort_products(self, sort_value):

        dropdown = self.is_visible(self.SORT_DROPDOWN)

        Select(dropdown).select_by_value(sort_value)

    def get_product_names(self):

        return [
            product["name"]
            for product in self.get_all_products()
        ]

    def get_product_prices(self):

        return [
            product["price"]
            for product in self.get_all_products()
        ]

    # Logout functionality
    def logout(self):

        self.click(self.MENU_BUTTON)

        self.click(self.LOGOUT_BUTTON)

    
    # Reset application state
    def reset_app_state(self):

        # Open the hamburger menu
        self.click(self.MENU_BUTTON)

        # Wait until Reset App State is clickable
        self.wait.until(
            EC.element_to_be_clickable(self.RESET_BUTTON)
        )

        # Click Reset App State
        self.click(self.RESET_BUTTON)

        # Wait until the cart badge disappears
        self.wait.until(
            EC.invisibility_of_element_located(self.CART_COUNT)
        )
