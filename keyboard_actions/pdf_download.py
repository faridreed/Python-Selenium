import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service

location = os.getcwd()

serv_obj = Service(r"C:\Drivers\geckodriver-v0.36.0-win64\geckodriver.exe")
# settings
ops = webdriver.FirefoxOptions()
ops.set_preference("browser.helperApps.neverAsk.saveToDisk","application/pdf")
ops.set_preference("browser.download.manager.showWhenStarting",False)
ops.set_preference("browser.download.folderList",2) # 0-desktop, 1-default, 2-desired location
ops.set_preference("browser.download.dir",location)
ops.set_preference("pdfjs.disabled", True)
driver = webdriver.Firefox(service = serv_obj, options = ops)

