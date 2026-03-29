import time
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class BaseDriver:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 30)

    def page_scroll(self):
        """
        Scrolls to bottom of page until no more new content loads
        """

        page_length = self.driver.execute_script(
            "window.scrollTo(0, document.body.scrollHeight);"
            "return document.body.scrollHeight;"
        )

        match = False

        while not match:
            last_count = page_length
            time.sleep(3)

            page_length = self.driver.execute_script(
                "window.scrollTo(0, document.body.scrollHeight);"
                "return document.body.scrollHeight;"
            )

            if last_count == page_length:
                match = True

        time.sleep(4)

    def wait_for_presence_of_all_elements(self, locator_type, locator):
        list_of_elements = self.wait.until(EC.presence_of_all_elements_located((
            locator_type, locator
        )))
        return list_of_elements

    # Wait for single element clickable
    def wait_until_clickable(self, locator_type, locator):
        return self.wait.until(
            EC.element_to_be_clickable((locator_type, locator))
        )

    # Wait for visibility of element
    def wait_until_visible(self, locator_type, locator):
        return self.wait.until(
            EC.visibility_of_element_located((locator_type, locator))
        )

    # Wait for element to disappear (loader use case)
    def wait_until_invisible(self, locator_type, locator):
        return self.wait.until(
            EC.invisibility_of_element_located((locator_type, locator))
        )