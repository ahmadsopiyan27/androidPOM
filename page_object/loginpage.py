from appium.webdriver.common.appiumby import AppiumBy


class LoginPage:
    def __init__(self, driver):
        self.driver = driver

    def input_username(self):
        self.driver.find_element(AppiumBy.ID, 'com.code2lead.kwad:id/Et4').send_keys('admin@gmail.com')

    def input_password(self):
        self.driver.find_element(AppiumBy.ID, 'com.code2lead.kwad:id/Et5').send_keys('admin123')

    def click_submit(self):
        self.driver.find_element(AppiumBy.ID, 'com.code2lead.kwad:id/Btn3').click()