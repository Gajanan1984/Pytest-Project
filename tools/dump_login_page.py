from selenium import webdriver
from selenium.webdriver.chrome.options import Options

opts = Options()
opts.add_argument('--headless=new')
opts.add_argument('--no-sandbox')

driver = webdriver.Chrome(options=opts)
try:
    driver.get('https://opensource-demo.orangehrmlive.com/web/index.php/auth/login')
    with open('D:/PythonProject/login/login_page_dump.html','w',encoding='utf-8') as f:
        f.write(driver.page_source)
    print('Wrote dump to D:/PythonProject/login/login_page_dump.html')
finally:
    driver.quit()
