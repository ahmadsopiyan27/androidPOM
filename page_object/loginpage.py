from appium.webdriver.common.appiumby import AppiumBy
from locators.login import Locator
from Data.input import Credential

class LoginPage:
    def __init__(self, driver):
        self.driver = driver

    def input_username(self):
        self.driver.find_element(AppiumBy.ID,Locator.input_username).send_keys(Credential.username)

    def input_password(self):
        self.driver.find_element(AppiumBy.ID,Locator.input_password).send_keys(Credential.password)

    def click_submit(self):
        self.driver.find_element(AppiumBy.ID,Locator.submit_button).click()