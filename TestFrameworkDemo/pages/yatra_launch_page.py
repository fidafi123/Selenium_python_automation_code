import logging
from datetime import datetime
from selenium.webdriver.common.by import By
from base.base_driver import BaseDriver
from pages.search_flights_results_page import SearchFlightsResultsPage

from utilities.utils import Utils


class LaunchPage(BaseDriver):
    log = Utils.custom_logger(loglevel=logging.INFO)
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        #self.wait = wait

    # Locators
    DEPART_FROM_FIELD = "//p[text()='Departure From']"
    LOCATION_INPUT = "#input-with-icon-adornment"
    LOCATION_SUGGESTION = "//li[contains(.,'{}')]"

    GOING_TO_FIELD = "//p[text()='Going To']"
    DESTINATION_INPUT_FIELD = "//input[@id='input-with-icon-adornment']"
    GOING_TO_SUGGESTION = "//li[contains(.,'{}')]"

    DEPART_DATE_CALENDAR = "//div[@class='css-13lub7m']"
    CALENDAR_WIDGET = "//div[contains(@class,'react-datepicker')]"
    DATE_BY_AREA = "//div[@aria-label='{}']"

    SEARCH_BTN_FIELD = "//button[normalize-space()='Search']"

    # -------------------- Element Methods ------------------------

    def get_depart_from_field(self):
        return self.wait_until_clickable(By.XPATH, self.DEPART_FROM_FIELD)

    def get_location_input(self):
        return self.wait_until_clickable(By.CSS_SELECTOR, self.LOCATION_INPUT)

    def get_location_suggestion(self, location):
        return self.wait_until_clickable(By.XPATH, self.LOCATION_SUGGESTION.format(location))


    def get_going_to_field(self):
        return self.wait_until_clickable(By.XPATH, self.GOING_TO_FIELD)

    def get_destination_input(self):
        return self.driver.find_element(By.XPATH, self.DESTINATION_INPUT_FIELD)

    def get_going_to_suggestion(self, destination):
        return self.wait_until_clickable(By.XPATH, self.GOING_TO_SUGGESTION.format(destination))


    def get_depart_date_calendar(self):
        return self.wait_until_clickable(By.XPATH, self.DEPART_DATE_CALENDAR)

    def get_calendar_widget(self):
        return self.wait_until_clickable(By.XPATH, self.CALENDAR_WIDGET)

    def get_date_by_area(self, aria_label):
        return self.wait_until_clickable(By.XPATH, self.DATE_BY_AREA.format(aria_label))


    def search_btn(self):
        return self.wait_until_clickable(By.XPATH, self.SEARCH_BTN_FIELD)

    # ------------------ Action Methods ------------------

    # provide going from location
    def depart_from(self , depart_location):
        self.get_depart_from_field().click()
        self.get_location_input().send_keys(depart_location)
        self.get_location_suggestion(depart_location).click()


    # provide going to location
    def going_to(self, going_to_location):
        self.get_going_to_field().click()
        self.get_destination_input().send_keys(going_to_location)
        self.get_going_to_suggestion(going_to_location).click()
        # going_to = self.wait_until_clickable(
        #     By.XPATH, "//p[text()='Going To']"
        # )
        # going_to.click()
        #
        # destination = self.driver.find_element(By.XPATH, "//input[@id='input-with-icon-adornment']")
        # destination.send_keys(going_to_location)
        # self.wait_until_clickable(By.XPATH, f"//li[contains(.,'{going_to_location}')]").click()


    # select departure date
    def select_date_aria(self, date_str):
        #print(f"\n📅 Selecting date: {date_str}")
        self.log.info("Selecting date: %s",date_str)
        # Convert input date to required aria format
        # Example aria: "Choose Monday, February 16th, 2026"
        if isinstance(date_str, datetime):
            date_obj = date_str
        else:
            date_obj = datetime.strptime(date_str, "%d-%m-%Y")
        day = date_obj.day
        suffix = "th" if 11 <= day <= 13 else {1: "st", 2: "nd", 3: "rd"}.get(day % 10, "th")
        aria_label = f"Choose {date_obj.strftime('%A, %B')} {day}{suffix}, {date_obj.year}"

        # Open departure calendar
        #print(f"🔎 Generated aria-label: {aria_label}")
        self.log.info("Generated aria-label: %s", aria_label)
        # self.wait_until_clickable(By.XPATH, "//div[@class='css-13lub7m']").click()
        self.get_depart_date_calendar().click()

        #  Wait for calendar to be visible
        # self.wait_until_visible(
        #     By.XPATH, "//div[contains(@class,'react-datepicker')]"
        # )
        self.get_calendar_widget()

        # Click the required date
        self.log.info("Clicking target date on calendar...")
        # target_date = self.wait_until_clickable(
        #     By.XPATH, f"//div[@aria-label='{aria_label}']"
        # )
        # target_date.click()
        self.get_date_by_area(aria_label).click()
        self.log.info("Date selected successfully!")


    # Click on the flight Search button
    def search_click(self):
        self.search_btn().click()
        self.log.info("Clicked search button")

    def search_flights(self, depart_from_location, going_to_location, departure_date):
        self.depart_from(depart_from_location)
        self.going_to(going_to_location)
        self.select_date_aria(departure_date)
        self.search_btn().click()
        search_flights_result_ob = SearchFlightsResultsPage(self.driver)
        return search_flights_result_ob



