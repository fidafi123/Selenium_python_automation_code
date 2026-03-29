import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

class DemoFindElementByIDandName():
    def locate_by_id_demo(self):
        driver.get('https://www.yatra.com/')
        #driver.find_element(By.ID, 'mobile-number').send_keys('test@test.com')
        #driver.find_element(By.CLASS_NAME, 'style_input__KIaTp').send_keys('testdata@test.com')
        #driver.find_element(By.XPATH, "//input[@id='mobile-number']").send_keys('testdata@test.com')
        #driver.find_element(By.CSS_SELECTOR, "#mobile-number").send_keys("testing_using_css_selector@test.com")
        #list_of_input_elements = driver.find_elements(By.TAG_NAME, 'input')
        #print(len(list_of_input_elements))
        #list_a = driver.find_elements(By.TAG_NAME, 'a')
        # print(len(list_a))
        # for i in list_a:
        #     print(i.text)
        textdata = driver.find_element(By.CSS_SELECTOR, '.activeHolder.style_tab__zW5BC').text
        print(textdata)

        time.sleep(4)
findbyid = DemoFindElementByIDandName()
findbyid.locate_by_id_demo()
