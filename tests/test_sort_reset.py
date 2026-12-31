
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


def test_sort_products_by_price_low_to_high(driver):

    logger.info("Testing price sorting")

    inventory = login_to_application(driver)

    inventory.sort_products("lohi")

    prices = inventory.get_product_prices()

    assert prices == sorted(prices)

    logger.info("Price low-to-high sorting verified")


def test_sort_products_by_name_z_to_a(driver):

    logger.info("Testing name sorting")

    inventory = login_to_application(driver)

    inventory.sort_products("za")

    names = inventory.get_product_names()

    assert names == sorted(
        names,
        reverse=True
    )

    logger.info("Name Z-to-A sorting verified")


def test_reset_app_state(driver):

    logger.info("Testing Reset App State")

    inventory = login_to_application(driver)

    # Add three products
    selected_products = inventory.select_random_products(3)

    inventory.add_products_to_cart(
        selected_products
    )

    assert inventory.get_cart_count() == 3

    # Reset application state
    inventory.reset_app_state()

    assert inventory.get_cart_count() == 0

    # Open cart and verify it is empty
    inventory.open_cart()

    cart = CartPage(driver)

    assert cart.get_cart_products() == []

    logger.info("Reset App State verified successfully")
