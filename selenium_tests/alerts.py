from selenium.webdriver import Firefox
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
import time

serv_obj = Service(r"C:\Drivers\geckodriver-v0.36.0-win64\geckodriver.exe")
driver = Firefox(service=serv_obj)

driver.get('https://the-internet.herokuapp.com/javascript_alerts')
driver.maximize_window()

# opens the alert window
driver.find_element(By.XPATH, "//button[normalize-space()='Click for JS Prompt']").click()
time.sleep(3)

alertwindow = driver.switch_to.alert
print(alertwindow.text)
alertwindow.send_keys('welcome')
alertwindow.accept() # will close the alert window by clicking OK
# To click cancel
# alertwindow.dismiss()

# # To pass authentication-> username: admin | password: admin
# driver.get('http://admin:admin@the-internet.herokuapp.com/basic_auth')
# driver.maximize_window()