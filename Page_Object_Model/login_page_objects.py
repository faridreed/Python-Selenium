from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import Firefox

class LoginPage:
    # Locators
    txtbox_username_id = 'Email'
    textbox_password_id = 'Password'
    button_login_xpath = "//button[normalize-space()='Log in']"

    # Constructor
    def __init__(self, driver):
        self.driver = driver

    # Action Methods
    def setUserName(self, username):
        usernametxt = self.driver.find_element(By.ID, self.txtbox_username_id)
        usernametxt.clear()
        usernametxt.send_keys(username)

    def setPassword(self, password):
        passwordtxt = self.driver.find_element(By.ID, self.textbox_password_id)
        passwordtxt.clear()
        passwordtxt.send_keys(password)

    def ClickLogin(self):
        self.driver.find_element(By.XPATH, self.button_login_xpath).click()
