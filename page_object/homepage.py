from appium.webdriver.common.appiumby import AppiumBy


class HomePage:
    def __init__(self, driver):
        self.driver = driver

    def click_login_button(self):
        self.driver.find_element(AppiumBy.ID, 'com.code2lead.kwad:id/Login').click() #login

