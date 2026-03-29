from selenium import webdriver
import time

from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

class DemoImplicit:
    def demo_implicit(self):
        driver.implicitly_wait(10)
        driver.get("https://login.salesforce.com/?locale=in")
        driver.maximize_window()
        driver.find_element(By.ID, "username").send_keys("test_username")
        driver.find_element(By.ID, "password").send_keys("test_password")
impwait = DemoImplicit()
impwait.demo_implicit()