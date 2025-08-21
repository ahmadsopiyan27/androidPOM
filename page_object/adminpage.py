from appium.webdriver.common.appiumby import AppiumBy
from locators.admin import Locator

class AdminPage:
    def __init__(self, driver):
        self.driver = driver

    def check_admin_title(self):
        check_admin_title =self.driver.find_element(AppiumBy.XPATH,Locator.check_admin_title).text
        return check_admin_title