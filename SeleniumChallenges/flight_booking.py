from selenium.webdriver import Firefox
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
import time

serv_obj = Service(r"C:\Drivers\geckodriver-v0.36.0-win64\geckodriver.exe")
driver = Firefox(service=serv_obj)

driver.get("https://blazedemo.com/")
driver.maximize_window()
driver.implicitly_wait(10)

# Selecting Portland
driver.find_element(By.XPATH, "//select[@name='fromPort']").click()
driver.find_element(By.XPATH, "/html/body/div[3]/form/select[1]/option[4]").click()
time.sleep(3)

# Selecting London
driver.find_element(By.XPATH,"//select[@name='toPort']").click()
driver.find_element(By.XPATH, "/html/body/div[3]/form/select[2]/option[3]").click()

# Clicking on Find Flights
driver.find_element(By.XPATH, "//input[@value='Find Flights']").click()

# Finding number of flights
flights = driver.find_elements(By.XPATH, "//tbody/tr")
num_of_flights = len(flights)
print(num_of_flights)

# Clicking on 2nd Choose This Flight button
driver.find_element(By.XPATH, "//tbody/tr[2]/td[1]/input[1]").click()

# Checking if United is displayed
united_display = driver.find_element(By.XPATH, "//p[normalize-space()='Airline: United']").is_displayed()
if united_display == True:
    print('United is Displayed')


flight_num_display = driver.find_element(By.XPATH, "//p[normalize-space()='Flight Number: UA954']").is_displayed()
if flight_num_display == True:
    print("Flight numer is displayed")

price_display = driver.find_element(By.XPATH, "//p[normalize-space()='Price: 400']").is_displayed()
if price_display == True:
    print("Price is displayed")

fees_taxes_display = driver.find_element(By.XPATH, "//p[normalize-space()='Arbitrary Fees and Taxes: 514.76']").is_displayed()
if fees_taxes_display == True:
    print("Fees and Taxes are displayed")

time.sleep(3)

# Filling out the form
driver.find_element(By.XPATH,"//input[@id='inputName']").send_keys("First Last")
driver.find_element(By.XPATH,"//input[@id='address']").send_keys("123 Main St.")
driver.find_element(By.XPATH, "//input[@id='city']").send_keys("San Diego")
driver.find_element(By.XPATH, "//input[@id='state']").send_keys("California")
driver.find_element(By.XPATH, "//input[@id='zipCode']").send_keys("91947")
driver.find_element(By.XPATH,"//select[@id='cardType']").click()
driver.find_element(By.XPATH, "/html/body/div[2]/form/div[6]/div/select/option[2]").click()
driver.find_element(By.XPATH, "//input[@id='creditCardNumber']").send_keys("2222333344445555")
driver.find_element(By.XPATH, "//input[@id='creditCardNumber']").clear()
driver.find_element(By.XPATH, "//input[@id='creditCardNumber']").send_keys("4")
driver.find_element(By.XPATH, "//input[@id='creditCardYear']").clear()
driver.find_element(By.XPATH, "//input[@id='creditCardYear']").send_keys("2025")
driver.find_element(By.XPATH, "//input[@id='nameOnCard']").send_keys("John Smith")
driver.find_element(By.XPATH, "//input[@value='Purchase Flight']").click()

purchase_confirmed = driver.find_element(By.XPATH, "//h1[normalize-space()='Thank you for your purchase today!']").is_displayed()
if purchase_confirmed == True:
    print("Purchase Completed")