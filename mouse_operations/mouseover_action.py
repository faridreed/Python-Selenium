from selenium.webdriver import Firefox, ActionChains
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.wait import WebDriverWait

serv_obj = Service(r"C:\Drivers\geckodriver-v0.36.0-win64\geckodriver.exe")
driver = Firefox(service=serv_obj)

driver.get("https://iaula.edu/")
driver.maximize_window()

acedemics = driver.find_element(By.XPATH, "//a[@class='sf-with-ul-pre sf-with-ul'][normalize-space()='Academics']")
sch_and_prg = driver.find_element(By.XPATH, "/html/body/div[3]/div/header/div[2]/div/div[2]/div[1]/ul/li[2]/div/div/div[1]/div/ul/li[1]/a")

act = ActionChains(driver)
act.move_to_element(acedemics).move_to_element(sch_and_prg).click().perform()
