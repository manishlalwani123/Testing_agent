
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def create_browser(headless=False):
    """Create and return a Chrome browser instance."""

    chrome_options = Options()

    if headless:
        chrome_options.add_argument("--headless=new")

    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--disable-notifications")

    driver = webdriver.Chrome(options=chrome_options)

    return driver
