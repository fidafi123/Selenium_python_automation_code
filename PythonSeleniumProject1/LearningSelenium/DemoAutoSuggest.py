from datetime import datetime

from selenium import webdriver
import time

from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select


driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

class DemoAutoSuggest:
    def demo_auto_suggest_drop_down(self):
        driver.get("https://yatra.com/")
        driver.maximize_window()
        popup_close = driver.find_elements(By.CSS_SELECTOR, "span[class='style_cross__q1ZoV'] img[alt='cross']")
        if popup_close:
            popup_close[0].click()
        #driver.find_element(By.XPATH, "//button[@id='simple-tab-0']//span[@class='MuiTouchRipple-root css-w0pj6f']").click()
        depart_from = driver.find_element(By.XPATH, "//body/div[@id='__next']/div[contains(@class,'MuiBox-root css-1p0qt9j')]/div[contains(@class,'MuiBox-root css-myprt3')]/div[contains(@class,'MuiBox-root css-1ng6cxl')]/div/div[contains(@class,'MuiBox-root css-f2dvjr')]/div[contains(@class,'MuiBox-root css-1lvcfa2')]/div[contains(@class,'MuiBox-root css-18zxh2g')]/div[contains(@class,'searchBox MuiBox-root css-y8t0y4')]/div[1]")
        depart_from.click()
        time.sleep(2)
        lc = driver.find_element(By.CSS_SELECTOR, "#input-with-icon-adornment")
        lc.send_keys("New Delhi")
        time.sleep(2)
        #depart_from.send_keys(Keys.ENTER)
        # wait for suggestion and click New Delhi
        # wait for suggestion list
        suggestions = wait.until(EC.presence_of_all_elements_located((
            By.XPATH, "//div[contains(@class,'MuiBox-root')]//ul/div/li"
        )))

        print(len(suggestions))
        # loop and click matching option
        for city in suggestions:
            if "New Delhi" in city.text:
                print(f"Found ", city.text)
                city.click()
                time.sleep(4)
                break

        going_to = driver.find_element(By.XPATH, "//body/div[@id='__next']/div[@class='MuiBox-root css-1p0qt9j']/div[@class='MuiBox-root css-myprt3']/div[@class='MuiBox-root css-1ng6cxl']/div/div[@class='MuiBox-root css-f2dvjr']/div[@class='MuiBox-root css-1lvcfa2']/div[@class='MuiBox-root css-18zxh2g']/div[@class='searchBox MuiBox-root css-y8t0y4']/div[3]")
        going_to.click()
        time.sleep(2)
        destination = driver.find_element(By.XPATH, "//input[@id='input-with-icon-adornment']")
        destination.send_keys("Mumbai")
        time.sleep(2)

        # wait for suggestion list
        suggestions = wait.until(EC.presence_of_all_elements_located((
            By.XPATH, "//div[contains(@class,'MuiBox-root')]//ul/div/li"
        )))

        print(len(suggestions))
        # loop and click matching option
        for city in suggestions:
            if "Mumbai" in city.text:
                print(city.text)
                city.click()
                time.sleep(4)
                break

        #setting date
        # departure_date = driver.find_element(By.XPATH, "//div[@aria-label='Departure Date inputbox']")
        # departure_date.click()
        # time.sleep(2)
        # driver.find_element(By.XPATH, "//div[@aria-label='Choose Monday, February 16th, 2026']").click()
        # time.sleep(2)

        self.select_date_aria(driver, "20-02-2026")

    def select_date_aria(self,driver, date_str):
        print(f"\n📅 Selecting date: {date_str}")
        # Convert input date to required aria format
        # Example aria: "Choose Monday, February 16th, 2026"
        date_obj = datetime.strptime(date_str, "%d-%m-%Y")

        day = date_obj.day
        suffix = "th" if 11 <= day <= 13 else {1: "st", 2: "nd", 3: "rd"}.get(day % 10, "th")

        aria_label = f"Choose {date_obj.strftime('%A, %B')} {day}{suffix}, {date_obj.year}"

        # Open departure calendar
        print(f"🔎 Generated aria-label: {aria_label}")
        wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//div[@aria-label='Departure Date inputbox']"))
        ).click()

        time.sleep(4)

        # Click the required date
        print("🟢 Clicking target date on calendar...")
        wait.until(EC.element_to_be_clickable(
            (By.XPATH, f"//div[@aria-label='{aria_label}']"))
        ).click()

        print("✅ Date selected successfully!")
        time.sleep(4)


auto_suggest = DemoAutoSuggest()
auto_suggest.demo_auto_suggest_drop_down()



