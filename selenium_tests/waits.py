from selenium.common import NoSuchElementException, ElementNotVisibleException, ElementNotSelectableException
from selenium.webdriver import Chrome
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

serv_obj = Service(r"C:\Drivers\chromedriver-win64\chromedriver-win64\chromedriver.exe")
driver = Chrome(service = serv_obj)

mywait = WebDriverWait(driver, 10, poll_frequency = 2, ignored_exceptions = [NoSuchElementException,
                                                                            ElementNotVisibleException,
                                                                            ElementNotSelectableException,
                                                                            Exception])

driver.get('https://www.google.com/')
driver.maximize_window()


sel_search = driver.find_element(By.NAME, "q")
sel_search.send_keys("Selenium")
sel_search.submit()

searchlink = mywait.until(EC.presence_of_element_located((By.XPATH, "//h3[text()='Selenium'")))
searchlink.click()



# input()