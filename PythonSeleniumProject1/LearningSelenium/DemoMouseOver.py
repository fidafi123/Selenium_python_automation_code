from selenium import webdriver
import time
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

class DemoMouseOver:
    def demo_mouse_over(self):
        driver.get("https://www.browserstack.com/guide/mouse-hover-in-selenium")
        driver.maximize_window()
        button_developers = driver.find_element(By.XPATH, "//button[@id='developers-dd-toggle']")
        action_chains = ActionChains(driver)
        action_chains.move_to_element(button_developers).perform()
        time.sleep(3)
        driver.find_element(By.XPATH, "//a[contains(@class,'bstack-mm-link bstack-mm-dev-link-documentation')]//span[@class='item-text'][normalize-space()='Documentation']").click()
        time.sleep(3)

dm = DemoMouseOver()
dm.demo_mouse_over()

