from selenium.webdriver import Firefox, ActionChains, Keys
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.common.by import By
import time

serv_obj = Service(r"C:\Drivers\geckodriver-v0.36.0-win64\geckodriver.exe")
driver = Firefox(service = serv_obj)
driver.implicitly_wait(10)

driver.get("https://text-compare.com/")
driver.maximize_window()

input1 = driver.find_element(By.ID, "inputText1")
input2 = driver.find_element(By.ID, "inputText2")

input1.send_keys("Welcome to Selenium")

act = ActionChains(driver)

# Input 1 - CTRL + A
act.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).perform()

# CTRL + C
act.key_down(Keys.CONTROL).send_keys('c').key_up(Keys.CONTROL).perform()

# Press TAB key to move to input2
act.send_keys(Keys.TAB).perform()

# Press CTRL + V
act.key_down(Keys.CONTROL).send_keys('v').key_up(Keys.CONTROL).perform()