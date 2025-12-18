import time
from selenium.webdriver import Firefox
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service
import os

location = os.getcwd()

serv_obj = Service(r"C:\Drivers\geckodriver-v0.36.0-win64\geckodriver.exe")
driver = Firefox(service = serv_obj)
driver.implicitly_wait(10)

driver.get("https://demo.nopcommerce.com/")
driver.maximize_window()

driver.save_screenshot(location + r"\\screenshot.png")

# driver.get_screenshot_as_png()
# driver.get_full_page_screenshot_as_base64()
# driver.get_full_page_screenshot_as_file()