from selenium.webdriver import Chrome
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

serv_obj = Service(r"C:\Drivers\chromedriver-win64\chromedriver-win64\chromedriver.exe")
driver = Chrome(service = serv_obj)

driver.get('https://orangehrm.com/')
driver.maximize_window()

driver.find_element(By.XPATH, "//*[text() = 'Pricing']").click()
# driver.find_element(By.XPATH,"//form[@id='Form_submitForm']//input[@id='Form_submitForm_action_request']").click()

input("Enter")