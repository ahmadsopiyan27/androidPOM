from config import config
from locators.login import LoginLocators
from page_object.base_page import BasePage

class LoginPage(BasePage):
    def input_username(self, username: str = config.username):
        self.type_id(LoginLocators.USERNAME_INPUT, username)

    def input_password(self, password: str = config.password):
        self.type_id(LoginLocators.PASSWORD_INPUT, password)

    def click_submit(self):
        self.tap_id(LoginLocators.SUBMIT_BUTTON)
