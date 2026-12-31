
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutPage(BasePage):

    # Customer details locators
    FIRST_NAME = (By.ID, "first-name")

    LAST_NAME = (By.ID, "last-name")

    POSTAL_CODE = (By.ID, "postal-code")

    CONTINUE_BUTTON = (By.ID, "continue")

    # Order summary locators
    SUMMARY_ITEMS = (By.CLASS_NAME, "cart_item")

    FINISH_BUTTON = (By.ID, "finish")

    CONFIRMATION_MESSAGE = (
        By.CLASS_NAME,
        "complete-header"
    )

    # Enter customer details
    def enter_customer_details(
        self, first_name, last_name, postal_code
    ):

        self.enter_text(
            self.FIRST_NAME, first_name
        )

        self.enter_text(
            self.LAST_NAME, last_name
        )

        self.enter_text(
            self.POSTAL_CODE, postal_code
        )

        self.click(self.CONTINUE_BUTTON)

    # Fetch order summary
    def get_order_summary(self):

        items = self.find_elements(
            self.SUMMARY_ITEMS
        )

        products = []

        for item in items:

            name = item.find_element(
                By.CLASS_NAME,
                "inventory_item_name"
            ).text

            price_text = item.find_element(
                By.CLASS_NAME,
                "inventory_item_price"
            ).text

            products.append({

                "name": name,

                "price": float(
                    price_text.replace("$", "")
                )

            })

        return products

    # Complete order
    def finish_order(self):

        self.click(self.FINISH_BUTTON)

    # Get confirmation message
    def get_confirmation_message(self):

        return self.get_text(
            self.CONFIRMATION_MESSAGE
        )
