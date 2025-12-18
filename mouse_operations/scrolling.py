from selenium.webdriver import Firefox, ActionChains
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.wait import WebDriverWait

serv_obj = Service(r"C:\Drivers\geckodriver-v0.36.0-win64\geckodriver.exe")
driver = Firefox(service=serv_obj)
driver.implicitly_wait(10)

driver.get("https://www.countries-ofthe-world.com/all-countries.html")
driver.maximize_window()

# 1. Scroll down by pixel
# driver.execute_script("window.scrollBy(0,1000)")
# value = driver.execute_script("return window.pageYOffset;")
# print(value)

# 2. Scroll down till an element is visible
# country = driver.find_element(By.XPATH, "//li[normalize-space()='Turkey']")
# driver.execute_script("arguments[0].scrollIntoView();", country)
# value = driver.execute_script("return window.pageYOffset;")
# print(value)

# 3. Scroll down till the end of the page
driver.execute_script("window.scrollBy(0, document.body.scrollHeight)")
value = driver.execute_script("return window.pageYOffset;")
print(value)

time.sleep(5)

# 4. Scroll up to the top/back to the initial position
driver.execute_script("window.scrollBy(0, -document.body.scrollHeight)")

