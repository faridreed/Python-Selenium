from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver import Firefox
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.wait import WebDriverWait

serv_obj = Service(r"C:\Drivers\geckodriver-v0.36.0-win64\geckodriver.exe")
driver = Firefox(service=serv_obj)

driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
driver.maximize_window()

driver.find_element(By.NAME, 'username').send_keys("Admin")
driver.find_element(By.NAME, 'password').send_keys('admin123')
driver.find_element(By.XPATH, "//button[normalize-space()='Login']").click()
time.sleep(3)

driver.find_element(By.XPATH, "//aside[@class='oxd-sidepanel']//li[1]").click()
driver.implicitly_wait(10)

rows = driver.find_element(By.XPATH, "//div[@class='oxd-table-body']/div[@role='row']")
print(len(rows))

# employee = driver.find_elements(By.XPATH, " //div[@role='rowgroup']//div//div[1]//div[5]")

count = 0
for r in range(1, len(rows) + 1):
    enable = driver.find_element(By.XPATH, f"//div[@role='rowgroup']//div[1]//div[{r}]//div[5]").text
    if enable == 'Enable':
        count += 1

print(f'Number of enabled employee: {count}')





