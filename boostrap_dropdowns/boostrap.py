import time
from selenium.webdriver import Firefox
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service

serv_obj = Service(r"C:\Drivers\geckodriver-v0.36.0-win64\geckodriver.exe")
driver = Firefox(service = serv_obj)
driver.implicitly_wait(10)

driver.get("https://www.dummyticket.com/dummy-ticket-for-visa-application/")
driver.maximize_window()

driver.find_element(By.XPATH, "//*[@id='select2-billing_country-container']").click()

countries = driver.find_elements(By.XPATH, "//ul[@id='select2-billing_country-results']/li")

for country in countries:
    if country.text == 'Azerbaijan':
        country.click()


