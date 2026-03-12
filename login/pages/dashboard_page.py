from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class DashboardPage:
    _header = (By.TAG_NAME, "h6")

    def __init__(self, driver: WebDriver):
        self.driver = driver

    def is_displayed(self) -> bool:
        try:
            header = self.driver.find_element(*self._header)
            return "Dashboard" in header.text
        except Exception:
            return False
