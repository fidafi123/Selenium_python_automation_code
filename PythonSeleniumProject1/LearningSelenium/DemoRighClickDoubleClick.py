from selenium import webdriver
import time

from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

class DemoRightDoubleClick:
    def demo_right_double_click(self):
        driver.get("https://demo.guru99.com/test/simple_context_menu.html")
        driver.maximize_window()
        action_chains = ActionChains(driver)

        #right click
        right_click_button = driver.find_element(By.XPATH, "//span[@class='context-menu-one btn btn-neutral']")
        copy_element = driver.find_element(By.XPATH, "//span[normalize-space()='Copy']")
        action_chains.context_click(right_click_button).perform()
        time.sleep(3)
        copy_element.click()
        time.sleep(3)
        print(driver.switch_to.alert.text)
        driver.switch_to.alert.accept()
        time.sleep(3)

        #double click
        double_click_button = driver.find_element(By.XPATH, "//button[normalize-space()='Double-Click Me To See Alert']")
        action_chains.double_click(double_click_button).perform()
        time.sleep(3)
        print(driver.switch_to.alert.text)
        driver.switch_to.alert.accept()
        time.sleep(2)



drightclick = DemoRightDoubleClick()
drightclick.demo_right_double_click()
