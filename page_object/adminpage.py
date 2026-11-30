from locators.admin import AdminLocators
from page_object.base_page import BasePage

class AdminPage(BasePage):
    def check_admin_title(self):
        return self.text_xpath(AdminLocators.TITLE)
