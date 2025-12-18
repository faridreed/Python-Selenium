import time
from selenium import webdriver
from selenium.webdriver import Firefox, Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options


def headless_firefox():
    serv_obj = Service(r"C:\Drivers\geckodriver-v0.36.0-win64\geckodriver.exe")
    ops = webdriver.FirefoxOptions()
    ops.headless = True
    driver = Firefox(service = serv_obj, options = ops)
    return driver

my_driver = headless_firefox()
my_driver.get("https://demo.nopcommerce.com/")
my_driver.maximize_window()

print(my_driver.title)
print(my_driver.current_url)

