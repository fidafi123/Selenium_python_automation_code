import time
from selenium import webdriver
from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

wait = WebDriverWait(driver, 10)

class DemoHiddentSate:
    def demo_is_displayed(self):
        driver.get("https://www.w3schools.com/howto/howto_js_toggle_hide_show.asp")
        display_status1 = driver.find_element(By.XPATH, "//div[@id='myDIV']").is_displayed()
        print(display_status1)
        time.sleep((2))
        driver.find_element(By.XPATH, "//button[normalize-space()='Toggle Hide and Show']").click()
        display_status2 = driver.find_element(By.XPATH, "//div[@id='myDIV']").is_displayed()
        time.sleep(2)
        print(display_status2)

    def demo_is_displayed_yatra(self):
        driver.get("https://www.yatra.com/")
        time.sleep(2)
        popup_close = driver.find_elements(By.CSS_SELECTOR, "span[class='style_cross__q1ZoV'] img[alt='cross']")
        if popup_close:
            popup_close[0].click()
        driver.find_element(By.XPATH, "//span[normalize-space()='Hotels']").click()
        time.sleep(2)
        # driver.find_element(By.XPATH, "//div[contains(@class,'SearchPanel_roomDetails__jjS6x')]//div[contains(@class,'SearchInputField_searchRegionInfo__R91xS')]").click()
        # time.sleep(2)
        # open Rooms & Guests (correct element)
        wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//p[contains(text(),'Room') or contains(text(),'Guest')]")
        )).click()

        driver.find_element(By.XPATH, "//div[contains(@class,'SelectRoom_selectorGroup__mWhJB')]//div[2]//button[2]").click()
        time.sleep(2)
        display_age_1 = driver.find_element(By.XPATH, "//div[contains(@class,'SelectRoom_selectorWrapper__OLC0A')]//button[1]").is_displayed()
        print(display_age_1)
        time.sleep(2)
        driver.find_element(By.CSS_SELECTOR, "div[class='SelectRoom_selectorGroup__mWhJB'] button[aria-label='0']").click()
        try:
            display_age_2 = driver.find_element(By.XPATH, "//div[contains(@class,'SelectRoom_selectorWrapper__OLC0A')]//div[contains(@class,'SelectRoom_radioButtons__mXa0q')]").is_displayed()
        except NoSuchElementException:
            display_age_2 = False
            print(display_age_2)





hidden_state = DemoHiddentSate()
#hidden_state.demo_is_displayed()
hidden_state.demo_is_displayed_yatra()