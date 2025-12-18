from selenium.webdriver import Firefox, ActionChains
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.wait import WebDriverWait

serv_obj = Service(r"C:\Drivers\geckodriver-v0.36.0-win64\geckodriver.exe")
driver = Firefox(service=serv_obj)
driver.implicitly_wait(10)

driver.get("https://www.jqueryscript.net/demo/Price-Range-Slider-jQuery-UI/")
driver.maximize_window()

min_slider = driver.find_element(By.XPATH, "//div[@id='slider-range']//span[1]")
max_slider = driver.find_element(By.XPATH, "//div[@id='slider-range']//span[2]")

print('Location of sliders before moving:')
print(f"Min Slider: {min_slider.location}")  # {'x': 59, 'y': 250}
print(f"Max Slider: {max_slider.location}") # {'x': 612, 'y': 250}
print()

act = ActionChains(driver)

act.drag_and_drop_by_offset(min_slider, 100, 0).perform()
act.drag_and_drop_by_offset(max_slider, -39, 0).perform()

print('Location of sliders after moving:')
print(f"Min Slider: {min_slider.location}")  # {'x': 159, 'y': 250}
print(f"Max Slider: {max_slider.location}") # {'x': 574, 'y': 250}