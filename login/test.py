import unittest
from selenium.common.exceptions import WebDriverException
from selenium import webdriver

class TestWebDriverInitialization(unittest.TestCase):
    def initializes_webdriver_successfully(self):
        try:
            driver = webdriver.Chrome()
            driver.quit()
        except WebDriverException:
            self.fail("WebDriverException raised during initialization")

    def raises_exception_for_invalid_driver(self):
        with self.assertRaises(WebDriverException):
            webdriver.InvalidDriver()
