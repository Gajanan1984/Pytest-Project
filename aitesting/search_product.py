import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.mark.selenium
def test_search_tshirts_displays_faded_short_sleeve():
    options = Options()
    options.add_argument('--start-maximized')
    driver = webdriver.Chrome(options=options)
    try:
        driver.get("http://www.automationpractice.pl/index.php")
        search_box = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "search_query_top"))
        )
        search_box.clear()
        search_box.send_keys("T-shirts")
        search_box.send_keys(Keys.RETURN)
        result = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "//a[@class='product-name' and contains(text(), 'Faded Short Sleeve T-shirts')]")
        ))
        assert "Faded Short Sleeve T-shirts" in result.text
    finally:
        driver.quit()

