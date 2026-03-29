from selenium import webdriver
import time

from selenium.webdriver.common.alert import Alert
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

class DemoJsAlerts:
    def demo_js_alerts(self):
        driver.get("https://www.w3schools.com/js/tryit.asp?filename=tryjs_prompt")
        driver.maximize_window()
        driver.switch_to.frame("iframeResult")

        #accept alert
        driver.find_element(By.CSS_SELECTOR, "button[onclick='myFunction()']").click()
        time.sleep(2)
        driver.switch_to.alert.accept()

        #dismiss alert
        driver.find_element(By.CSS_SELECTOR, "button[onclick='myFunction()']").click()
        time.sleep(2)
        driver.switch_to.alert.dismiss()

        #send a text
        driver.find_element(By.CSS_SELECTOR, "button[onclick='myFunction()']").click()
        time.sleep(2)
        print(driver.switch_to.alert.text)
        driver.switch_to.alert.send_keys("testdata")
        time.sleep(2)
        #driver.switch_to.alert.accept()
        #another way to accept
        Alert(driver).accept()
        time.sleep(2)

js_alerts = DemoJsAlerts()
js_alerts.demo_js_alerts()