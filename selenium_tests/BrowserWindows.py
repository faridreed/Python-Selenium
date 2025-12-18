from selenium.webdriver import Firefox
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
import time

serv_obj = Service(r"C:\Drivers\geckodriver-v0.36.0-win64\geckodriver.exe")
driver = Firefox(service=serv_obj)

driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
driver.maximize_window()

# window_id = driver.current_window_handle # 8af71d5c-71ea-4795-816d-7e1abecb2224
# print(window_id)

driver.find_element(By.LINK_TEXT, "OrangeHRM, Inc").click()
window_ids = driver.window_handles

# Approach 1
# parent_window_id = window_ids[0] # 6645ad1a-9723-474c-aa0e-ce9f451e960f
# child_window_id = window_ids[1] # a734ac0b-3dd8-4867-852e-85b3d2a9a4ea
# # print(parent_window_id, child_window_id)
# driver.switch_to.window(child_window_id)
# print(driver.title)
#
# driver.switch_to.window(parent_window_id)
# print(driver.title)

# Approach 2-For many windows
# for winid in window_ids:
#     driver.switch_to.window(winid)
#     print(driver.title)

# To close a specific browser window
for winid in window_ids:
    driver.switch_to.window(winid)
    if driver.title == 'OrangeHRM':
        driver.close()