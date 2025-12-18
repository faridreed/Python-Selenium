import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By


# Storing our directory location in a variable
location = os.getcwd()

def chrome_setup():
    from selenium.webdriver.chrome.service import Service
    serv_obj = Service(r"C:\Drivers\chromedriver-win64\chromedriver-win64\chromedriver.exe")

    # Download file in desired location
    download_location = {"download.default_directory":location}
    ops = webdriver.ChromeOptions()
    ops.add_experimental_option("prefs", download_location )
    driver = webdriver.Chrome(service = serv_obj, options = ops)
    return driver

def edge_setup():
    from selenium.webdriver.edge.service import Service
    serv_obj = Service(r"C:\Drivers\edgedriver_win64\msedgedriver.exe")

    # Download file in desired location
    download_location = {"download.default_directory":location}
    ops = webdriver.EdgeOptions()
    ops.add_experimental_option("prefs", download_location )
    driver = webdriver.Edge(service = serv_obj, options = ops)
    return driver

def firefox_setup():
    from selenium.webdriver.firefox.service import Service
    serv_obj = Service(r"C:\Drivers\geckodriver-v0.36.0-win64\geckodriver.exe")
    # settings
    ops = webdriver.FirefoxOptions()
    ops.set_preference("browser.helperApps.neverAsk.saveToDisk","application/msword")
    ops.set_preference("browser.download.manager.showWhenStarting",False)
    ops.set_preference("browser.download.folderList",2) # 0-desktop, 1-default, 2-desired location
    ops.set_preference("browser.download.dir",location)
    driver = webdriver.Firefox(service = serv_obj, options = ops)
    return driver



# Automation code
# my_driver = chrome_setup()
my_driver = firefox_setup()
my_driver.get("https://file-examples.com/index.php/sample-documents-download/")
my_driver.maximize_window()
my_driver.find_element(By.XPATH, "(/html/body/div[1]/main/section/div/div[2]/div/div/table/tbody/tr[1]/td[3]/a").click()

# Website for all mime types
# https://www.sitepoint.com/mime-types-complete-list/