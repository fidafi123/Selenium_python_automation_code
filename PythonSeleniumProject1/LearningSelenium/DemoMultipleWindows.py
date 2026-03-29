from selenium import webdriver
import time
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

class DemoMultipleWindows:
    def demo_multi_windows(self):
        driver.get("https://yatra.com/")
        driver.maximize_window()
        popup_close = driver.find_elements(By.CSS_SELECTOR, "span[class='style_cross__q1ZoV'] img[alt='cross']")
        if popup_close:
            popup_close[0].click()
        parent_handle = driver.current_window_handle
        print(f"Parent handle: ",parent_handle)
        time.sleep(4)
        driver.find_element(By.CSS_SELECTOR, "img[alt='Tu Yaa Main - Movie Collab']").click()
        all_handles = driver.window_handles
        print(f"all handles: ", all_handles)
        time.sleep(4)
        for handle in all_handles:
            if handle != parent_handle:
                driver.switch_to.window(handle)
                driver.find_element(By.XPATH, "//a[@href='https://www.yatra.com/offer/details/icici-bank-emi-offers']//span[@class='wfull offer-content anim']").click()
                time.sleep(3)
                driver.close()
                time.sleep(2)
                break
        driver.switch_to.window(parent_handle)

demo_mw = DemoMultipleWindows()
demo_mw.demo_multi_windows()