import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

class DemoGetAttributeValue:
    def demo_get_attribute_value(self):
        driver.get("https://www.yatra.com/")
        attribute_value = driver.find_element(By.XPATH, "//input[@id='mobile-number']").get_attribute('type')
        print(attribute_value)

        time.sleep(3)

attr_value = DemoGetAttributeValue()
attr_value.demo_get_attribute_value()