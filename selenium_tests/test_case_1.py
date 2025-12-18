from selenium import webdriver
from selenium.webdriver.chrome.service import Service
import time
from selenium.webdriver.common.by import By

service = Service(r"C:\Drivers\chromedriver-win64\chromedriver-win64\chromedriver.exe")

driver = webdriver.Chrome(service=service)
driver.get("https://opensource-demo.orangehrmlive.com/")

# Add a short pause so the page loads
time.sleep(3)

driver.find_element(By.NAME, "username").send_keys("Admin")
driver.find_element(By.NAME, "password").send_keys("admin123")
driver.find_element(By.XPATH, "//button[@type='submit']").click()

act_title = driver.title
exp_title = 'OrangeHRM'
if act_title == exp_title:
    print('Login Test Passed')
else:
    print('Login Test Failed')

driver.close()

