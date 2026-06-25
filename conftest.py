import pytest
from pytest_html import extras

from pages.app_page import AppPage
from pages.form_page import FormPage
from pages.login_page import LoginPage
from utils.config import Config
from utils.driver_factory import create_driver
from utils.routes import ADMIN_PAGES
from utils.page_buttons import PAGE_BUTTON_CHECKS
from utils.page_forms import PAGE_FORM_CHECKS
from utils.screenshot import get_driver_from_item, save_screenshot


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, "extra", [])

    if report.failed and report.when in ("setup", "call"):
        driver = get_driver_from_item(item.funcargs)
        if driver is not None:
            try:
                filepath = save_screenshot(driver, item.nodeid)
                print(f"\nScreenshot saved: {filepath}")
                extra.append(extras.image(str(filepath)))
                extra.append(extras.url(driver.current_url, name="Page URL"))
            except Exception as exc:
                print(f"\nFailed to save screenshot: {exc}")

    report.extra = extra


def pytest_html_report_title(report):
    report.title = "Vetri Billing Test Report"


@pytest.fixture(scope="session")
def driver():
    browser = create_driver()
    browser.implicitly_wait(Config.IMPLICIT_WAIT)
    browser.maximize_window()
    yield browser
    browser.quit()


@pytest.fixture(scope="session")
def admin_session(driver):
    LoginPage(driver).login_as_admin(Config.ADMIN_USERNAME, Config.ADMIN_PASSWORD)
    yield driver


@pytest.fixture
def logged_in_admin(admin_session):
    return AppPage(admin_session)


@pytest.fixture
def logged_in_form_page(admin_session):
    return FormPage(admin_session)


@pytest.fixture(scope="function")
def login_driver():
    browser = create_driver()
    browser.implicitly_wait(Config.IMPLICIT_WAIT)
    browser.maximize_window()
    yield browser
    browser.quit()


@pytest.fixture
def login_page(login_driver):
    return LoginPage(login_driver)


@pytest.fixture
def app_page(admin_session):
    return AppPage(admin_session)


@pytest.fixture(params=ADMIN_PAGES, ids=[page["name"] for page in ADMIN_PAGES])
def admin_page(request):
    return request.param


@pytest.fixture(params=PAGE_BUTTON_CHECKS, ids=[page["name"] for page in PAGE_BUTTON_CHECKS])
def page_buttons(request):
    return request.param


@pytest.fixture(params=PAGE_FORM_CHECKS, ids=[page["name"] for page in PAGE_FORM_CHECKS])
def page_form(request):
    return request.param
