from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):
    ADMIN_ROLE = (By.XPATH, "//label[@class='role-btn' and .//input[@value='admin']]")
    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button.login-btn")
    WELCOME_HEADING = (By.XPATH, "//h2[contains(normalize-space(), 'Welcome Back')]")

    def open_login(self) -> None:
        self.open()

    def select_admin_role(self) -> None:
        self.click(self.ADMIN_ROLE)

    def enter_credentials(self, username: str, password: str) -> None:
        self.type_text(self.USERNAME, username)
        self.type_text(self.PASSWORD, password)

    def submit(self) -> None:
        self.click(self.LOGIN_BUTTON)

    def login_as_admin(self, username: str, password: str) -> None:
        self.open_login()
        self.select_admin_role()
        self.enter_credentials(username, password)
        self.submit()
        self.wait_for_url_contains("/dashboard")

    def is_loaded(self) -> bool:
        return self.title_contains("Login") and self.find(self.WELCOME_HEADING).is_displayed()
