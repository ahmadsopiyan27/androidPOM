import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class MobileConfig:
    appium_server_url: str = os.getenv("APPIUM_SERVER_URL", "http://127.0.0.1:4723")
    platform_name: str = os.getenv("PLATFORM_NAME", "Android")
    automation_name: str = os.getenv("AUTOMATION_NAME", "UiAutomator2")
    device_name: str = os.getenv("DEVICE_NAME", "Android Emulator")
    udid: str | None = os.getenv("DEVICE_UDID")
    app_package: str = os.getenv("APP_PACKAGE", "com.code2lead.kwad")
    app_activity: str = os.getenv("APP_ACTIVITY", "com.code2lead.kwad.MainActivity")
    username: str = os.getenv("TEST_USERNAME", "admin@gmail.com")
    password: str = os.getenv("TEST_PASSWORD", "admin123")
    wait_timeout: int = int(os.getenv("WAIT_TIMEOUT", "10"))


config = MobileConfig()
