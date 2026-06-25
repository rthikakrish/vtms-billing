from pages.login_page import LoginPage
from utils.config import Config


def test_admin_page_loads(logged_in_admin, admin_page):
    page = logged_in_admin
    page.open(admin_page["path"])
    page.verify_loaded(admin_page["title"], admin_page["heading"])


def test_admin_can_logout(logged_in_admin, admin_session):
    page = logged_in_admin
    page.logout()

    assert "Login" in page.driver.title

    LoginPage(admin_session).login_as_admin(Config.ADMIN_USERNAME, Config.ADMIN_PASSWORD)
