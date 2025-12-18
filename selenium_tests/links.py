from selenium.webdriver import Chrome
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import requests as requests
import time

serv_obj = Service(r"C:\Drivers\chromedriver-win64\chromedriver-win64\chromedriver.exe")
driver = Chrome(service=serv_obj)

# driver.get("https://demo.nopcommerce.com/")
# driver.maximize_window()


# Click on links
# driver.find_element(By.LINK_TEXT, "Digital downloads").click()

# Find the total number of links in a page
# links = driver.find_elements(By.XPATH, '//a')
# links = driver.find_elements(By.TAG_NAME, 'a')
# print("The total number of links: ", len(links))
# # Print all link texts
# for link in links:
#     print(link.text)

# Working with broken links

driver.get("http://www.deadlinkcity.com/")
driver.maximize_window()

alllinks = driver.find_elements(By.TAG_NAME, 'a')
count = 0
for link in alllinks:

    url = link.get_attribute('href')
    try:
        response = requests.head(url) # get the response from the server by sending the url
    except: # To not get an error
        None
    if response.status_code >= 400: # extract the status code from that response and check if over 400
        print(url, "is a broken link")
        count+=1
    else:
        print(url, "is a valid link")

print("Total number of broken links: ", count)

input("Enter: ")
