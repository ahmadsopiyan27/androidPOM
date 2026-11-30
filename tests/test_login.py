from page_object.adminpage import AdminPage
from page_object.homepage import HomePage
from page_object.loginpage import LoginPage


def test_valid_user_can_log_in(driver):
    home = HomePage(driver)
    login = LoginPage(driver)
    admin = AdminPage(driver)

    home.click_login_button()
    login.input_username()
    login.input_password()
    login.click_submit()

    assert admin.check_admin_title() == "Enter Admin"


