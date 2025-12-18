from selenium.webdriver import Firefox
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
import time

serv_obj = Service(r"C:\Drivers\geckodriver-v0.36.0-win64\geckodriver.exe")
driver = Firefox(service=serv_obj)
driver.implicitly_wait(10)

driver.get('https://testautomationpractice.blogspot.com/')
driver.maximize_window()

# driver.find_element(By.XPATH, "//button[@id='promptBtn']").click()
# alert = driver.switch_to.alert
# alert.send_keys('Farid')
# time.sleep(3)
# alert.accept()


search_box = driver.find_element(By.ID, "Wikipedia1_wikipedia-search-input")
search_box.send_keys('Selenium')
search_button = driver.find_element(By.XPATH, "//input[@type='submit']")
search_button.click()

search_results = driver.find_elements(By.XPATH, "//div[@id='Wikipedia1_wikipedia-search-results']//div/a")
print(len(search_results))

for link in search_results:
    print(link.text)
    link.click()


windows = driver.window_handles
for window in windows:
    driver.switch_to.window(window)
    print(driver.title)