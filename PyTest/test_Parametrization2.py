import pytest
from selenium.webdriver import Firefox
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service

class TestClass:
    @pytest.mark.parametrize('username, password',
                             [("student", "Password123"),
                              ("student", "pass"),
                              ('stu','Password123'),
                              ('stu','pass')
                              ]
                            )
    def test_login(self, username, password):
        self.serv_obj = Service("C:\Drivers\geckodriver-v0.36.0-win64\geckodriver.exe")
        self.driver = Firefox(service=self.serv_obj)
        self.driver.get("https://practicetestautomation.com/practice-test-login/")
        self.driver.find_element(By.ID, "username").send_keys(username)
        self.driver.find_element(By.ID, "password").send_keys(password)
        self.driver.find_element(By.ID, "submit").click()
        try:
            self.status = self.driver.find_element(By.XPATH, "/html/body/div/div/section/div/div/article/div[1]/h1").is_displayed()
            self.driver.close()
            assert self.status == True
        except:
            self.driver.close()
            assert False
