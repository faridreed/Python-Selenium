from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import Firefox
from selenium.webdriver.firefox.service import Service
from assignment_objects import RegisterPage


class TestRegister:
    def test_register(self):
        self.serv_obj = Service(r"C:\Drivers\geckodriver-v0.36.0-win64\geckodriver.exe")
        self.driver = Firefox(service=self.serv_obj)
        self.driver.get("https://demo.opencart.com/index.php?route=account/register")
        self.driver.maximize_window()
        self.driver.implicitly_wait(10)

        self.rp = RegisterPage(self.driver)
        self.rp.FirstName("Jackie")
        self.rp.LastName("Chan")
        self.rp.Email("jackiechan@gmail.com")
        self.rp.Password("1234")
        self.rp.Agreement()
        self.rp.Submit()
        self.account_created = self.driver.find_element(By.XPATH, "//h1[normalize-space()='Your Account Has Been Created!']")
        self.driver.close()
        assert self.account_created.text == "Your Account Has Been Created!"
