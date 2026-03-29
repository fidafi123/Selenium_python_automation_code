import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

class DemoWebElementSate:
    def demo_state_enabled(self):
        # driver.get("https://www.yatra.com/")
        # demo_state = driver.find_element(By.XPATH, "//button[normalize-space()='Login']").is_enabled()
        # print(demo_state)
        # time.sleep(2)

        driver.get("https://training.openspan.com/login")
        demo_state1 = driver.find_element(By.XPATH, "//input[@id='login_button']").is_enabled()
        print(demo_state1)
        time.sleep(2)
        driver.find_element(By.XPATH, "//input[@id='user_name']").send_keys("testdata@test.com")
        driver.find_element(By.XPATH, "//input[@id='user_pass']").send_keys("testpassword")
        demo_state2 = driver.find_element(By.XPATH, "//input[@id='login_button']").is_enabled()
        print(demo_state2)
        time.sleep(2)

element_state = DemoWebElementSate()
element_state.demo_state_enabled()
