import time
from selenium.webdriver import Firefox, Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service

serv_obj = Service(r"C:\Drivers\geckodriver-v0.36.0-win64\geckodriver.exe")
driver = Firefox(service = serv_obj)
driver.implicitly_wait(10)

driver.get("https://demo.nopcommerce.com/")
driver.maximize_window()

cookies = driver.get_cookies()


# for cookie in cookies:
#     # print(cookie['name'])
#     print(cookie.get('name'))

# Adding a new cookie
driver.add_cookie({"name": "MyCookie", "value": "1823"})
cookies = driver.get_cookies()


# Deleting a cookie
driver.delete_cookie("MyCookie")
driver.delete_all_cookies()
cookies = driver.get_cookies()
print(len(cookies))

driver.quit()