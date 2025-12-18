from selenium.webdriver import Firefox
from selenium.webdriver.firefox import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
import time

ops = Options()
ops.set_preference("dom.webnotifications.enabled", False)

serv_obj = Service(r"C:\Drivers\geckodriver-v0.36.0-win64\geckodriver.exe")
driver = Firefox(service=serv_obj, options = ops)

driver.get("https://whatmylocation.com/")
driver.maximize_window()