from selenium.webdriver import Firefox
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
import time

serv_obj = Service(r"C:\Drivers\geckodriver-v0.36.0-win64\geckodriver.exe")
driver = Firefox(service=serv_obj)

driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()

# 1) Count number of rows and columns from a table
num_of_rows = len(driver.find_elements(By.XPATH, "//table[@name='BookTable']/tbody/tr"))
num_of_columns = len(driver.find_elements(By.XPATH, "//table[@name='BookTable']/tbody/tr[1]/th"))
print(num_of_rows, num_of_columns)

# 2) Read specific row and column data
# data_sel = driver.find_element(By.XPATH, "//table[@name='BookTable']/tbody/tr[5]/td[1]").text
# data_java = driver.find_element(By.XPATH, "//table[@name='BookTable']/tbody/tr[3]/td[3]").text
# print(data_sel, data_java)

# 3) Read all rows and columns
# for r in range(2, num_of_rows + 1):
#     for c in range(1, num_of_columns + 1):
#         data = driver.find_element(By.XPATH, f"//table[@name='BookTable']/tbody/tr[{r}]/td[{c}]")
#         print(data.text)

# 4) Read data based on condition(List book names based on Author name Mukesh)
for r in range(2, num_of_rows + 1):
    author = driver.find_element(By.XPATH, f"//table[@name='BookTable']/tbody/tr[{r}]/td[2]").text
    if author == 'Mukesh':
        book = driver.find_element(By.XPATH, f"//table[@name='BookTable']/tbody/tr[{r}]/td[1]").text
        price = driver.find_element(By.XPATH, f"//table[@name='BookTable']/tbody/tr[{r}]/td[4]").text
        print(f"Book name: {book}")
        print(f"Price: {price}")

driver.close()