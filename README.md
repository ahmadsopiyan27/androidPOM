# Android Appium Page Object Framework

Maintainable Android UI automation for the Code2Lead demo application, built with Python, Appium, Pytest, and the Page Object Model.

## What this project demonstrates

- Page objects separated from test intent and locator definitions
- Explicit waits instead of global implicit waits
- Environment-based device, Appium server, application, and test-data configuration
- Reusable Pytest driver lifecycle
- Automatic screenshots when a test fails
- HTML reporting with `pytest-html`
- GitHub Actions checks for dependencies, Python syntax, and test discovery

## Structure

```text
.
├── config.py                 # Environment-backed configuration
├── locators/                 # Android locator definitions
├── page_object/              # Reusable user actions and page behavior
├── tests/
│   ├── conftest.py           # Driver fixture and failure evidence
│   └── test_login.py         # Business-focused login scenario
├── .env.example
└── pytest.ini
```

## Prerequisites

- Python 3.10+
- Java JDK
- Android SDK with ADB
- Appium 2 with the UiAutomator2 driver
- Android device or emulator with the demo application installed

Install the Appium driver:

```bash
appium driver install uiautomator2
```

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Update `.env` for the connected device. `DEVICE_UDID` is optional when only one device is available.

Confirm connectivity and start Appium:

```bash
adb devices
appium
```

## Run the test

```bash
pytest -v --html=reports/appium-report.html --self-contained-html
```

Failure screenshots are written to `screenshots/`.

## CI scope

The hosted GitHub Actions runner installs the dependencies, compiles the Python modules, and verifies that Pytest can discover the suite. Full E2E execution is intentionally not claimed in hosted CI because it requires an Android emulator/device, the demo APK, and an Appium service. The same test command can be connected to a self-hosted runner or device farm later.
