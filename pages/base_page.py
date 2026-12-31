
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:

    def __init__(self, driver):

        self.driver = driver

        self.wait = WebDriverWait(driver, 15)

    # Wait and click an element
    def click(self, locator):

        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )

        element.click()

    # Enter text into an input field
    def enter_text(self, locator, value):

        element = self.wait.until(
            EC.visibility_of_element_located(locator)
        )

        element.clear()
        element.send_keys(value)

    # Get element text
    def get_text(self, locator):

        element = self.wait.until(
            EC.visibility_of_element_located(locator)
        )

        return element.text

    # Check element visibility
    def is_visible(self, locator):

        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    # Find multiple visible elements
    def find_elements(self, locator):

        return self.wait.until(
            EC.visibility_of_all_elements_located(locator)
        )
