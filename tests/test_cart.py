
from config.settings import PASSWORD

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

from utils.logger import get_logger


logger = get_logger()


def login_to_application(driver):

    login_page = LoginPage(driver)

    login_page.open_application()

    login_page.login(
        "standard_user",
        PASSWORD
    )

    return InventoryPage(
        driver
    ).wait_for_inventory_page()


def test_random_product_selection(driver):

    logger.info("Starting random product selection test")

    inventory = login_to_application(driver)

    selected_products = inventory.select_random_products(4)

    assert len(selected_products) == 4

    for product in selected_products:

        logger.info(
            "Product: %s | Price: $%.2f",
            product["name"],
            product["price"]
        )


def test_add_four_products_to_cart(driver):

    logger.info("Starting add to cart test")

    inventory = login_to_application(driver)

    selected_products = inventory.select_random_products(4)

    inventory.add_products_to_cart(
        selected_products
    )

    cart_count = inventory.get_cart_count()

    assert cart_count == 4

    inventory.open_cart()

    cart = CartPage(driver)

    cart_products = cart.get_cart_products()

    assert len(cart_products) == 4

    expected_names = {
        product["name"]
        for product in selected_products
    }

    actual_names = {
        product["name"]
        for product in cart_products
    }

    assert actual_names == expected_names

    logger.info("Four products successfully added to cart")


def test_validate_cart_product_details(driver):

    logger.info("Starting cart validation test")

    inventory = login_to_application(driver)

    selected_products = inventory.select_random_products(4)

    expected_products = {
        product["name"]: product["price"]
        for product in selected_products
    }

    inventory.add_products_to_cart(
        selected_products
    )

    inventory.open_cart()

    cart = CartPage(driver)

    actual_products = cart.get_cart_products()

    actual_product_details = {
        product["name"]: product["price"]
        for product in actual_products
    }

    assert actual_product_details == expected_products

    assert all(
        product["quantity"] == 1
        for product in actual_products
    )

    logger.info("Cart product names and prices verified")
