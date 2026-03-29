from selenium import webdriver
import time
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

class DemoScreenshot:
    def demo_screenshot(self):
        driver.get("https://www.yatra.com/")
        driver.maximize_window()
        login_button = driver.find_element(By.XPATH, "//button[normalize-space()='Login']")
        login_button.screenshot(".\\test.png")

        login_button.click()
        time.sleep(2)
        driver.get_screenshot_as_file(".\\test1.png")
        driver.save_screenshot(".\\test2.png")

scrn = DemoScreenshot()
scrn.demo_screenshot()