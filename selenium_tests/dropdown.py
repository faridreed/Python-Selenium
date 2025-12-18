from selenium.webdriver import Chrome
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.select import Select

serv_obj = Service(r"C:\Drivers\chromedriver-win64\chromedriver-win64\chromedriver.exe")
driver = Chrome(service=serv_obj)

driver.get("https://www.opencart.com/index.php?route=account/register")
driver.maximize_window()

drpcountry_ele = driver.find_element(By.ID, "input-country")
drpcountry = Select(drpcountry_ele)

# To select the country from the dropdown(3 options)
# drpcountry.select_by_visible_text('Azerbaijan')
# drpcountry.select_by_value('15')
# drpcountry.select_by_index(16)

options_num = drpcountry.options # store all the options in options_num
print('Total number of countries:', len(options_num)) #get the total number of options

# Print each option
for option in options_num:
    print(option.text) #get the text from each option

# Selecting a country without built-in methods
for opt in options_num:
    if opt.text == 'Azerbaijan':
        opt.click()
        break

        
input('Enter')