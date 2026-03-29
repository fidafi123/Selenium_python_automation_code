import logging
from selenium.webdriver.common.by import By
from base.base_driver import BaseDriver
from utilities.utils import Utils


#from base.base_driver import BaseDriver


class SearchFlightsResultsPage(BaseDriver):
    log = Utils.custom_logger(loglevel=logging.INFO)
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        #self.wait = wait


    # ----------------- Locators ----------------------
    FLIGHT_ITEM_FIELD = "//div[contains(@class,'flightItem')]"

    FILTER_BY_1_STOP_ICON = "//p[normalize-space()='1']"
    FILTER_BY_2_STOP_ICON = "//p[normalize-space()='2']"
    FILTER_BY_NON_STOP_ICON = "//p[normalize-space()='0']"

    LOADER = "//div[contains(@class,'loader')]"

    # ---------------- Element Methods -------------------

    def get_flight_cards(self):
        return self.wait_for_presence_of_all_elements(By.XPATH, self.FLIGHT_ITEM_FIELD)

    def get_one_stop_filter(self):
        return self.wait_until_clickable(By.XPATH, self.FILTER_BY_1_STOP_ICON)

    def get_two_stop_filter(self):
        return self.wait_until_clickable(By.XPATH, self.FILTER_BY_2_STOP_ICON)

    def get_non_stop_filter(self):
        return self.wait_until_clickable(By.XPATH, self.FILTER_BY_NON_STOP_ICON)

    # ------------------------- Action Methods -------------------------------

    def wait_for_flight_cards(self):
        # flights = self.wait.until(EC.presence_of_all_elements_located((
        #     By.XPATH, "//div[contains(@class,'flightItem')]"
        # )))
        # flights = self.wait_for_presence_of_all_elements(By.XPATH, "//div[contains(@class,'flightItem')]")
        flights = self.get_flight_cards()
        #print(f"✅ Flights loaded: {len(flights)}")
        self.log.info("Flights loaded: %s ", len(flights))
        #print("Current URL:", self.driver.current_url)
        self.log.warning("Current URL: %s", self.driver.current_url)

    def filter_flights_by_stop(self, stop_type):
        filters = {
            "1 Stop" : self.get_one_stop_filter(),
            "2 Stops" : self.get_two_stop_filter(),
            "Non Stop" : self.get_non_stop_filter()
        }

        if stop_type not in filters:
            #print("Invalid stop filter provided")
            self.log.info("Invalid stop filter provided")
            return

        self.log.info("Applying filter: %s", stop_type)

        # Click the filter
        filters[stop_type].click()

        # wait for loader to disappear (important for Yatra)
        self.wait_until_invisible(By.XPATH, self.LOADER)

        # Wait until filtered flights appear
        self.wait.until(lambda d: any(
            stop_type.lower() in card.text.lower()
            for card in d.find_elements(By.XPATH, self.FLIGHT_ITEM_FIELD)
        ))
        #print(f"✅ Filter applied successfully: {stop_type}")
        self.log.info("Filter applied successfully: %s",stop_type)


    # def get_all_flight_cards(self):
    #     flight_cards = self.get_flight_cards()
    #     print(f"Filtered flights: {len(flight_cards)}")
    #     return flight_cards