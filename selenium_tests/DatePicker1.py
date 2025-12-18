from selenium.webdriver import Firefox
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.common.by import By
import time

serv_obj = Service(r"C:\Drivers\geckodriver-v0.36.0-win64\geckodriver.exe")
driver = Firefox(service=serv_obj)

driver.get("https://jqueryui.com/datepicker/")
driver.maximize_window()

iframe = driver.find_element(By.XPATH, "//iframe[@class='demo-frame']")
driver.switch_to.frame(iframe)

year = '2022'
month = 'March'
day = '30'
driver.find_element(By.XPATH, "//*[@id='datepicker']").click()
while True:
    yr = driver.find_element(By.XPATH, "//span[@class='ui-datepicker-year']").text
    mn = driver.find_element(By.XPATH, "//span[@class='ui-datepicker-month']").text
    if yr == year and mn == month:
        break
    else:
        driver.find_element(By.XPATH, "//a[@title='Prev']").click()

days = driver.find_elements(By.XPATH, "//tbody/tr/td/a")
for num in days:
    if num.text == day:
        num.click()
        break


# mm/dd/yyyy