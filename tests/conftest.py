from pathlib import Path

import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options

from config import config


@pytest.fixture
def driver():
    capabilities = {
        "platformName": config.platform_name,
        "appium:automationName": config.automation_name,
        "appium:deviceName": config.device_name,
        "appium:appPackage": config.app_package,
        "appium:appActivity": config.app_activity,
        "appium:noReset": False,
    }
    if config.udid:
        capabilities["appium:udid"] = config.udid

    mobile_driver = webdriver.Remote(
        config.appium_server_url,
        options=UiAutomator2Options().load_capabilities(capabilities),
    )
    yield mobile_driver
    mobile_driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when != "call" or not report.failed:
        return

    mobile_driver = item.funcargs.get("driver")
    if mobile_driver:
        output = Path("screenshots")
        output.mkdir(exist_ok=True)
        mobile_driver.save_screenshot(str(output / f"{item.name}.png"))
