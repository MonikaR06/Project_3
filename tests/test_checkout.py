
from config.settings import PASSWORD

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

from utils.logger import get_logger


logger = get_logger()


def test_complete_checkout_and_verify_order(driver, save_screenshot):

    logger.info("Starting checkout test")

    # Step 1: Login
    login_page = LoginPage(driver)

    login_page.open_application()

    login_page.login(
        "standard_user",
        PASSWORD
    )

    # Step 2: Open inventory
    inventory = InventoryPage(driver)

    inventory.wait_for_inventory_page()

    # Step 3: Select four random products
    selected_products = inventory.select_random_products(4)

    expected_products = {
        product["name"]: product["price"]
        for product in selected_products
    }

    # Step 4: Add products to cart
    inventory.add_products_to_cart(
        selected_products
    )

    assert inventory.get_cart_count() == 4

    # Step 5: Navigate to cart
    inventory.open_cart()

    cart = CartPage(driver)

    assert len(cart.get_cart_products()) == 4

    # Step 6: Proceed to checkout
    cart.click_checkout()

    checkout = CheckoutPage(driver)

    # Step 7: Enter customer details
    checkout.enter_customer_details(
        "Monika",
        "Tester",
        "636001"
    )

    # Step 8: Validate order summary
    order_summary = checkout.get_order_summary()

    actual_products = {
        product["name"]: product["price"]
        for product in order_summary
    }

    assert actual_products == expected_products

    # Step 9: Capture screenshot
    save_screenshot("order_summary.png")

    logger.info("Order summary screenshot captured")

    # Step 10: Finish order
    checkout.finish_order()

    confirmation = checkout.get_confirmation_message()

    assert "thank you for your order" in confirmation.lower()

    logger.info(
        "Order completed successfully: %s",
        confirmation
    )
