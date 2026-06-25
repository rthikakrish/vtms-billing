from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from utils.config import Config


def create_driver() -> webdriver.Remote:
    browser = Config.BROWSER

    if browser == "firefox":
        options = FirefoxOptions()
        if Config.HEADLESS:
            options.add_argument("-headless")
        return webdriver.Firefox(options=options)

    if browser == "edge":
        options = EdgeOptions()
        if Config.HEADLESS:
            options.add_argument("--headless=new")
        return webdriver.Edge(options=options)

    options = ChromeOptions()
    if Config.HEADLESS:
        options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    return webdriver.Chrome(options=options)
