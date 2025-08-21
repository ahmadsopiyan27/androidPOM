from appium.webdriver.common.appiumby import AppiumBy
from locators.home import locator


class HomePage:
    def __init__(self, driver):
        self.driver = driver

    def click_login_button(self):
        self.driver.find_element(AppiumBy.ID,locator.login_button).click() #login

