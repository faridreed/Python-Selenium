from selenium.webdriver import Firefox, ActionChains
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.wait import WebDriverWait

serv_obj = Service(r"C:\Drivers\geckodriver-v0.36.0-win64\geckodriver.exe")
driver = Firefox(service=serv_obj)
driver.implicitly_wait(10)

driver.get("https://www.w3schools.com/html/html5_draganddrop.asp")
driver.maximize_window()

source = driver.find_element(By.XPATH, "//div[@id='div1']")
target = driver.find_element(By.XPATH, "//div[@id='div2']")

act = ActionChains(driver)
act.drag_and_drop(source, target).perform()
