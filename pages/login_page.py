
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from config.settings import BASE_URL


class LoginPage(BasePage):

    # Locators
    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    def open_application(self):

        self.driver.get(BASE_URL)

    def login(self, username, password):

        self.enter_text(self.USERNAME, username)
        self.enter_text(self.PASSWORD, password)

        self.click(self.LOGIN_BUTTON)

    def get_error_message(self):

        return self.get_text(self.ERROR_MESSAGE)

    def is_login_button_visible(self):

        return self.is_visible(self.LOGIN_BUTTON).is_displayed()
