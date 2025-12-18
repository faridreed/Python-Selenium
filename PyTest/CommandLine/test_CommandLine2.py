import pytest
from selenium.webdriver import Firefox
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service

class TestCLI:

    def test_Logo(self, setup):
        self.driver = setup
        self.driver.get("https://practicetestautomation.com/practice-test-login/")
        try:
            self.status = self.driver.find_element(By.XPATH, "/html/body/div/div/header/div[2]/div/div/a/img").is_displayed()
            self.driver.close()
            assert self.status == True
        except:
            self.driver.close()
            assert False

    def test_Login(self, setup):
        self.driver = setup
        self.driver.get("https://practicetestautomation.com/practice-test-login/")
        self.driver.find_element(By.ID, "username").send_keys('student')
        self.driver.find_element(By.ID, "password").send_keys('Password123')
        self.driver.find_element(By.ID, "submit").click()
        try:
            self.status = self.driver.find_element(By.XPATH,"/html/body/div/div/section/div/div/article/div[1]/h1").is_displayed()
            self.driver.close()
            assert self.status == True
        except:
            self.driver.close()
            assert False