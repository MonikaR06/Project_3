
import pytest
import os

from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from utils.logger import get_logger


logger = get_logger()


@pytest.fixture
def driver():

    browser = None

    try:

        logger.info("Starting Chrome browser")

        options = Options()

        options.add_argument("--start-maximized")
        options.add_argument("--disable-notifications")
        options.add_argument("--disable-popup-blocking")

        # Run in headless mode when requested
        if os.getenv("HEADLESS", "false").lower() == "true":

            options.add_argument("--headless=new")
            options.add_argument("--window-size=1920,1080")

        browser = webdriver.Chrome(options=options)

        logger.info("Chrome browser launched successfully")

        yield browser

    except Exception:

        logger.exception("Browser or test execution failed")

        raise

    finally:

        if browser:

            logger.info("Closing Chrome browser")

            browser.quit()


@pytest.fixture
def save_screenshot(driver):

    def capture_screenshot(filename):

        os.makedirs("screenshots", exist_ok=True)

        screenshot_path = os.path.join(
            "screenshots",
            filename
        )

        driver.save_screenshot(screenshot_path)

        logger.info(
            "Screenshot saved: %s",
            screenshot_path
        )

        return screenshot_path

    return capture_screenshot
