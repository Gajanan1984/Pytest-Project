import pytest
from login.pages.login_page import LoginPage
from login.pages.dashboard_page import DashboardPage


@pytest.mark.smoke
def test_successful_login_shows_dashboard(driver):
    login = LoginPage(driver)
    login.load()
    login.login("Admin", "admin123")

    dashboard = DashboardPage(driver)

    # wait a short while for navigation (implicit wait usually short). Use simple polling.
    import time
    for _ in range(10):
        if dashboard.is_displayed():
            break
        time.sleep(0.5)

    assert dashboard.is_displayed(), "Dashboard was not displayed after valid login"


def test_invalid_login_shows_error_message(driver):
    login = LoginPage(driver)
    login.load()
    login.login("invalid_user", "badpass")

    import time
    # allow time for error message to appear
    for _ in range(10):
        err = login.get_error_message()
        if err:
            break
        time.sleep(0.3)

    assert "Invalid credentials" in login.get_error_message() or "Invalid" in login.get_error_message()
