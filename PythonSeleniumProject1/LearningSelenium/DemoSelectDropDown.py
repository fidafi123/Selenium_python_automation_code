from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select


driver = webdriver.Chrome()

class DemoDropDownSingleSelect:
    def demo_drop_down(self):
        driver.get("https://www.globalsqa.com/demo-site/select-dropdown-menu/")
        driver.maximize_window()
        dropdown = driver.find_element(By.XPATH, "//div[@class='single_tab_div resp-tab-content resp-tab-content-active']//p//select")
        dd = Select(dropdown)
        dd.select_by_index(1)
        time.sleep(3)
        dd.select_by_visible_text("Albania")
        time.sleep(3)
        dd.select_by_value("ALA")
        time.sleep(3)

drp = DemoDropDownSingleSelect()
drp.demo_drop_down()