from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utils.config import Config


class BasePage:
    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Config.EXPLICIT_WAIT)

    def open(self, path: str = "") -> None:
        if path.startswith("http://") or path.startswith("https://"):
            self.driver.get(path)
            return
        url = f"{Config.BASE_URL.rstrip('/')}/{path.lstrip('/')}"
        self.driver.get(url)

    def find(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def click(self, locator) -> None:
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def type_text(self, locator, text: str) -> None:
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator) -> str:
        return self.find(locator).text

    def wait_for_url_contains(self, fragment: str) -> None:
        self.wait.until(EC.url_contains(fragment))

    def title_contains(self, text: str) -> bool:
        return text in self.driver.title

    def get_main_heading(self) -> str:
        for selector in ("h2.page-title", "h2", "h1"):
            elements = self.driver.find_elements("css selector", selector)
            for element in elements:
                text = element.text.strip()
                if text:
                    return text
        return ""
