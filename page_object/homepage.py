from locators.home import HomeLocators
from page_object.base_page import BasePage


class HomePage(BasePage):
    def click_login_button(self):
        self.tap_id(HomeLocators.LOGIN_BUTTON)
