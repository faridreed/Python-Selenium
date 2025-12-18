from selenium.webdriver import Firefox, ActionChains
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.common.by import By
import time

serv_obj = Service(r"C:\Drivers\geckodriver-v0.36.0-win64\geckodriver.exe")
driver = Firefox(service = serv_obj)
driver.implicitly_wait(10)

driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()

name = driver.find_element(By.XPATH, "//*[@id='name']")
name.send_keys("Farid Abdurahmanov")
email = driver.find_element(By.ID, "email")
email.send_keys("farid.abdurahmanov")
phone = driver.find_element(By.ID, "phone")
phone.send_keys("123456")



point_me = driver.find_element(By.XPATH, "(//button[normalize-space()='Point Me'])[1]")
sliders = driver.find_element(By.XPATH, "(//div[@id='HTML7'])[1]")

driver.execute_script("arguments[0].scrollIntoView();", point_me)

act = ActionChains(driver)

time.sleep(3)
field1 = driver.find_element(By.ID, 'field1')
field1.clear()
field1.send_keys("WWWWWWWW")
copy_text = driver.find_element(By.XPATH, "(//button[normalize-space()='Copy Text'])[1]")
act.double_click(copy_text)
time.sleep(3)

source_drop = driver.find_element(By.ID, 'draggable')
target_drop = driver.find_element(By.ID, 'droppable')
act.drag_and_drop(source_drop, target_drop).perform()
time.sleep(3)

driver.execute_script("arguments[0].scrollIntoView();", sliders)

min_slider = driver.find_element(By.XPATH, "(//span[@class='ui-slider-handle ui-corner-all ui-state-default'])[1]")
max_slider = driver.find_element(By.XPATH, "(//span[@class='ui-slider-handle ui-corner-all ui-state-default'])[2]")
print(f"Min slider: {min_slider.location}")
print(f"Max slider: {max_slider.location}")
act.drag_and_drop_by_offset(min_slider, 50, 0).perform()
act.drag_and_drop_by_offset(max_slider, -50, 0).perform()
time.sleep(3)

driver.execute_script("arguments[0].scrollIntoView();", point_me)
time.sleep(3)
act.move_to_element(point_me).perform()
time.sleep(3)
driver.find_element(By.XPATH, "/html/body/div[4]/div[2]/div[2]/div[2]/div[2]/div[2]/div[2]/div/div[4]/div[1]/div/div/div[5]/div[1]/div/table/tbody/tr[2]/td[4]/input").click()
