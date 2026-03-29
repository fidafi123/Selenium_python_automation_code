from selenium import webdriver
import time

from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

class DemoDragDrop:
    def demo_drag_drop(self):
        driver.get("https://jqueryui.com/droppable/")
        driver.maximize_window()
        driver.switch_to.frame(driver.find_element(By.XPATH, "//iframe[@class='demo-frame']"))
        drag_element = driver.find_element(By.ID, "draggable")
        drop_element = driver.find_element(By.ID, "droppable")
        print(drag_element.text)
        # ActionChains(driver).drag_and_drop(drag_element, drop_element).perform()
        # print(drop_element.text)

        #using offset
        ActionChains(driver).drag_and_drop_by_offset(drag_element, 100, 100).perform()
        print("dropped by offset")
        time.sleep(4)

dd = DemoDragDrop()
dd.demo_drag_drop()


