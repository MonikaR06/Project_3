
import pytest

from config.settings import USERS, PASSWORD

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

from utils.logger import get_logger


logger = get_logger()


@pytest.mark.parametrize(
    "username,expected",
    USERS.items()
)
def test_login_with_predefined_users(
    driver, username, expected
):

    logger.info("Testing login for user: %s", username)

    login_page = LoginPage(driver)

    login_page.open_application()

    login_page.login(username, PASSWORD)

    if expected == "locked":

        error = login_page.get_error_message()

        assert "locked out" in error.lower()

        logger.info("Locked user access denied successfully")

    else:

        inventory = InventoryPage(driver)

        inventory.wait_for_inventory_page()

        assert "inventory" in driver.current_url

        logger.info("Login successful for: %s", username)


def test_login_with_invalid_credentials(driver):

    logger.info("Testing invalid login credentials")

    login_page = LoginPage(driver)

    login_page.open_application()

    login_page.login(
        "invalid_user",
        "wrong_password"
    )

    error = login_page.get_error_message()

    assert "username and password do not match" in error.lower()

    logger.info("Invalid login rejected successfully")


def test_logout_functionality(driver):

    logger.info("Testing logout functionality")

    login_page = LoginPage(driver)

    login_page.open_application()

    login_page.login(
        "standard_user",
        PASSWORD
    )

    inventory = InventoryPage(driver)

    inventory.wait_for_inventory_page()

    inventory.logout()

    assert login_page.is_login_button_visible()

    logger.info("Logout functionality verified")


def test_cart_icon_visibility(driver):

    logger.info("Testing cart icon visibility")

    login_page = LoginPage(driver)

    login_page.open_application()

    login_page.login(
        "standard_user",
        PASSWORD
    )

    inventory = InventoryPage(driver)

    inventory.wait_for_inventory_page()

    cart_icon = inventory.is_visible(
        inventory.CART_ICON
    )

    assert cart_icon.is_displayed()

    logger.info("Cart icon is visible")
