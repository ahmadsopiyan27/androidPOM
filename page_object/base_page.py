from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config import config


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, config.wait_timeout)

    def tap_id(self, locator: str) -> None:
        self.wait.until(EC.element_to_be_clickable((AppiumBy.ID, locator))).click()

    def type_id(self, locator: str, value: str) -> None:
        element = self.wait.until(EC.visibility_of_element_located((AppiumBy.ID, locator)))
        element.clear()
        element.send_keys(value)

    def text_xpath(self, locator: str) -> str:
        return self.wait.until(EC.visibility_of_element_located((AppiumBy.XPATH, locator))).text
