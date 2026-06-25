import re
from datetime import datetime
from pathlib import Path

from selenium.webdriver.remote.webdriver import WebDriver

from utils.config import Config


def _sanitize_filename(name: str) -> str:
    return re.sub(r"[^\w\-_.]", "_", name)


def save_screenshot(driver: WebDriver, test_nodeid: str) -> Path:
    screenshot_dir = Path(Config.SCREENSHOT_DIR)
    screenshot_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{_sanitize_filename(test_nodeid)}_{timestamp}.png"
    filepath = screenshot_dir / filename

    driver.save_screenshot(str(filepath))
    return filepath


def get_driver_from_item(funcargs: dict):
    for name in (
        "driver",
        "admin_session",
        "login_driver",
        "logged_in_admin",
        "logged_in_form_page",
        "login_page",
        "app_page",
    ):
        fixture = funcargs.get(name)
        if fixture is None:
            continue
        if isinstance(fixture, WebDriver):
            return fixture
        if hasattr(fixture, "driver"):
            return fixture.driver
    return None
