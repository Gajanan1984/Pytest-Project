from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    URL = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 15)

    # locators (multiple strategies)
    _username_by_name = (By.NAME, "username")
    _password_by_name = (By.NAME, "password")
    _username_by_placeholder = (By.XPATH, "//input[@placeholder='Username']")
    _password_by_placeholder = (By.XPATH, "//input[@placeholder='Password']")
    _login_button = (By.XPATH, "//button[@type='submit']")
    _error_message = (By.CSS_SELECTOR, "div.orangehrm-login-error")

    def load(self):
        self.driver.get(self.URL)

    def _find_username_element(self):
        # try multiple locator strategies because page is a SPA and may render differently
        try:
            return self.wait.until(EC.visibility_of_element_located(self._username_by_name))
        except Exception:
            pass
        try:
            return self.wait.until(EC.visibility_of_element_located(self._username_by_placeholder))
        except Exception:
            pass
        # fallback: any text input
        return self.wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@type='text' or @type='email']")))

    def _find_password_element(self):
        try:
            return self.wait.until(EC.visibility_of_element_located(self._password_by_name))
        except Exception:
            pass
        try:
            return self.wait.until(EC.visibility_of_element_located(self._password_by_placeholder))
        except Exception:
            pass
        return self.wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@type='password']")))

    def login(self, username: str, password: str):
        user_el = self._find_username_element()
        try:
            user_el.clear()
            user_el.send_keys(username)
        except Exception:
            # if element is not a standard input, set via JS
            try:
                self.driver.execute_script("arguments[0].value = arguments[1]; arguments[0].dispatchEvent(new Event('input'));", user_el, username)
            except Exception:
                pass

        pass_el = self._find_password_element()
        try:
            pass_el.clear()
            pass_el.send_keys(password)
        except Exception:
            try:
                self.driver.execute_script("arguments[0].value = arguments[1]; arguments[0].dispatchEvent(new Event('input'));", pass_el, password)
            except Exception:
                pass

        btn = self.wait.until(EC.element_to_be_clickable(self._login_button))
        btn.click()

    def get_error_message(self) -> str:
        try:
            el = self.wait.until(EC.visibility_of_element_located(self._error_message))
            return el.text
        except Exception:
            try:
                el = self.driver.find_element(By.CSS_SELECTOR, "div[role='alert']")
                return el.text
            except Exception:
                return ""
