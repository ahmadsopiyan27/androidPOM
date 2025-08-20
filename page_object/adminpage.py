from appium.webdriver.common.appiumby import AppiumBy

class AdminPage:
    def __init__(self, driver):
        self.driver = driver

    def check_admin_title(self):
        check_admin_title =self.driver.find_element(AppiumBy.XPATH, '//android.widget.TextView[@text="Enter Admin"]').text
        return check_admin_title