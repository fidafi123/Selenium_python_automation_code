from selenium import webdriver
import time
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

class DemoJs:
    def demo_Js(self):
        #driver.get("https://training.rcvacademy.com/")
        driver.execute_script("window.open('https://training.rcvacademy.com/', '_self');")
        time.sleep(5)
        driver.maximize_window()
        demo_element = driver.execute_script("return document.getElementsByTagName('a')[9];")
        driver.execute_script("arguments[0].click();", demo_element)

demojs = DemoJs()
demojs.demo_Js()