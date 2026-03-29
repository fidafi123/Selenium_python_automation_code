from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select


driver = webdriver.Chrome()

class DemoMultiSelectListDropDown:
    def demo_multi_select_list_dd(self):
        driver.get("https://demoqa.com/select-menu")
        driver.maximize_window()
        dd_demo = driver.find_element(By.XPATH, "//select[@id='cars']")
        dd_multi = Select(dd_demo)
        dd_multi.select_by_index(0)
        time.sleep(2)
        dd_multi.select_by_visible_text("Opel")
        time.sleep(2)
        dd_multi.select_by_value("saab")
        time.sleep(2)
        dd_multi.select_by_index(3)
        time.sleep(2)

        dd_multi.deselect_by_index(0)
        time.sleep(2)
        dd_multi.deselect_by_visible_text("Opel")
        time.sleep(2)
        dd_multi.deselect_by_value("saab")
        time.sleep(2)

        dd_multi.deselect_all()

drp = DemoMultiSelectListDropDown()
drp.demo_multi_select_list_dd()