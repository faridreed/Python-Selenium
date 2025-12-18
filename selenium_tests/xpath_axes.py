from selenium.webdriver import Chrome
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

serv_obj = Service(r"C:\Drivers\chromedriver-win64\chromedriver-win64\chromedriver.exe")
driver = Chrome(service = serv_obj)

driver.get('https://www.alibaba.com/')

driver.get('https://www.amazon.com/')
driver.back()
driver.forward()

driver.refresh()
driver.quit()
# Application Commands
# print(driver.title)
# print(driver.current_url)
# print(driver.page_source)

# Conditional Commands
# search_box = driver.find_element(By.XPATH, "//input[@id='small-searchterms']")
# print(search_box.is_displayed())
# print(search_box.is_enabled())
# male_check = driver.find_element(By.XPATH, "//input[@id='gender-male']")
# male_check.click()
# print(male_check.is_selected())

# Browser Commands
# driver.find_element(By.XPATH, "//a[normalize-space()='OrangeHRM, Inc']").click()
# time.sleep(5)
# driver.quit()

# Navigational Commands
# driver.get('https://www.alibaba.com/')
# driver.get('https://www.amazon.com/')
# driver.back()
# driver.forward()
# driver.refresh()
# driver.quit()

input("enter")
