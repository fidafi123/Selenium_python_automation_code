from selenium import webdriver
import time
from selenium.webdriver.common.by import By


driver = webdriver.Chrome()

class DemoRadioButton:
    def demo_check_radio(self):
        driver.get("https://www.ironspider.ca/forms/checkradio.htm")
        driver.maximize_window()
        print(driver.find_element(By.XPATH, "//form[contains(text(),'Your current web browser is:')]//input[2]").is_selected())
        driver.find_element(By.XPATH, "//form[contains(text(),'Your current web browser is:')]//input[2]").click()
        time.sleep(2)
        var1 = driver.find_element(By.XPATH, "//form[contains(text(),'Your current web browser is:')]//input[2]").is_selected()
        print(var1)
        var2 = driver.find_element(By.XPATH, "//form[contains(text(),'Your current web browser is:')]//input[1]").is_selected()
        print(var2)


checkradio = DemoRadioButton()
checkradio.demo_check_radio()