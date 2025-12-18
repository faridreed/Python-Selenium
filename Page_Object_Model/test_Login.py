from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import Firefox
from selenium.webdriver.firefox.service import Service
from login_page_objects import LoginPage

class TestLogin:
    def test_login(self):
        self.serv_obj = Service(r"C:\Drivers\geckodriver-v0.36.0-win64\geckodriver.exe")
        self.driver = Firefox(service=self.serv_obj)
        self.driver.get("https://admin-demo.nopcommerce.com/login?returnUrl=%2Fadmin%2F")
        self.driver.maximize_window()

        self.lp = LoginPage(self.driver)
        self.lp.setUserName("admin@yourstore.com")
        self.lp.setPassword("admin")
        self.lp.ClickLogin()
        self.driver.implicitly_wait(10)
        self.act_title = self.driver.find_element(By.XPATH, "//h1[normalize-space()='Dashboard']")
        self.driver.close()
        assert self.act_title == 'Dashboard'