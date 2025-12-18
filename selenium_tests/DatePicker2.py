from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver import Firefox
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
import time

from selenium.webdriver.support.wait import WebDriverWait

serv_obj = Service(r"C:\Drivers\geckodriver-v0.36.0-win64\geckodriver.exe")
driver = Firefox(service=serv_obj)

driver.get("https://www.dummyticket.com/dummy-ticket-for-visa-application/")
driver.maximize_window()

driver.find_element(By.XPATH, "//input[@id='product_549']").click()

first_name = driver.find_element(By.XPATH, "//*[@id='travname']")
first_name.send_keys('Brad')

last_name = driver.find_element(By.XPATH, "//input[@id='travlastname']")
last_name.send_keys('Pitt')


purpose = Select(
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "reasondummy"))
    )
)
purpose.select_by_visible_text('Visa extension')

# state_pick = Select(driver.find_element(By.XPATH, "//*[@id='billing_state']"))
# state_pick.select_by_visible_text('California')