from pages.login_page import LoginPage
from utils.config import Config


def test_admin_login_success(login_page):
    login_page.login_as_admin(Config.ADMIN_USERNAME, Config.ADMIN_PASSWORD)

    assert "/dashboard" in login_page.driver.current_url
    assert "Admin Dashboard" in login_page.driver.title


def test_login_page_loads(login_page):
    login_page.open_login()

    assert login_page.is_loaded()


def test_invalid_login_shows_error(login_page):
    login_page.open_login()
    login_page.select_admin_role()
    login_page.enter_credentials("invalid_user", "wrong_password")
    login_page.submit()

    assert "/dashboard" not in login_page.driver.current_url
    assert "Login" in login_page.driver.title
