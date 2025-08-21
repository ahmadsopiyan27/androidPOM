from appium.webdriver.common.appiumby import AppiumBy
from locators.login import Locator


class LoginPage:
    def __init__(self, driver):
        self.driver = driver

    def input_username(self):
        self.driver.find_element(AppiumBy.ID,Locator.input_username).send_keys('admin@gmail.com')

    def input_password(self):
        self.driver.find_element(AppiumBy.ID,Locator.input_password).send_keys('admin123')

    def click_submit(self):
        self.driver.find_element(AppiumBy.ID,Locator.submit_button).click()