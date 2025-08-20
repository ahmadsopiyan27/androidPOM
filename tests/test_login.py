from appium import webdriver
from appium.options.android.uiautomator2.base import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import os
import pytest
from page_object.homepage import HomePage
from page_object.loginpage import LoginPage
from page_object.adminpage import AdminPage




def clear_data():
    os.system('adb clearapp com.code2lead.kwad')
# seting capabilities

def init_driver():
    options = UiAutomator2Options()
    options.app_package = "com.code2lead.kwad"
    options.app_activity = "com.code2lead.kwad.MainActivity"
    options.platform_name = "Android"
    options.udid = "RRCT20019EJ"
    driver = webdriver.Remote('http://127.0.0.1:4723',options=options)
    driver.implicitly_wait(10)

    return driver

    
    


@pytest.fixture
def setup():
    driver = init_driver() #precondition

    yield driver

    driver.quit()





def test_login_positif(setup):
    Home = HomePage(setup)
    Login = LoginPage(setup)
    admin = AdminPage(setup)

    Home.click_login_button()
    Login.input_username()
    Login.input_password()
    Login.click_submit()

    
    check_admin_title = admin.check_admin_title()
    assert check_admin_title == 'Enter Admin'



