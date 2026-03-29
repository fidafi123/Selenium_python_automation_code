from selenium import webdriver
import time
from selenium.webdriver.common.by import By


driver = webdriver.Chrome()

class DemoCheckBox:
    def demo_check_box(self):
        driver.get("https://www.ironspider.ca/forms/checkradio.htm")
        driver.maximize_window()
        driver.find_element(By.XPATH, "//input[@value='red']").click()
        time.sleep(2)
        var1 = driver.find_element(By.XPATH, "//input[@value='red']").is_selected()
        print(var1)
        var2 = driver.find_element(By.XPATH, "//input[@value='yellow']").is_selected()
        print(var2)


checkbox = DemoCheckBox()
checkbox.demo_check_box()