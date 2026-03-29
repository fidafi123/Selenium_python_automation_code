from selenium import webdriver
import time
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

class DemoIframe:
    def demo_iframe(self):
        driver.get("https://www.w3schools.com/tags/tryit.asp?filename=tryhtml_iframe_frameborder_css")
        driver.maximize_window()
        # #switch with iframe locator
        # driver.switch_to.frame(driver.find_element(By.XPATH, "//iframe[@id='iframeResult']"))

        # #switch with id
        # driver.switch_to.frame("iframeResult")

        # switch with name
        driver.switch_to.frame("iframeResult")
        # switch with index
        driver.switch_to.frame(0)
        driver.find_element(By.XPATH, "//div[@id='tnb-login-btn']//span[@class='button-text'][normalize-space()='Sign In']").click()
        time.sleep(4)

diframe = DemoIframe()
diframe.demo_iframe()