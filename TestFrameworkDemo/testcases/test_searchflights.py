#import pytest
import logging
import unittest
from ddt import ddt, data, unpack, file_data
import pytest
from pages.yatra_launch_page import LaunchPage
from utilities.utils import Utils


##fluent exception
#wait = WebDriverWait(driver, 10, 2, ignored_exceptions=[ElementClickInterceptedException])
@pytest.mark.usefixtures("setup")
@ddt
class DemoTestSearchAndVerifyFilter(unittest.TestCase):
    log = Utils.custom_logger(loglevel=logging.INFO)
    @pytest.fixture(autouse=True)
    def class_setup(self):
        self.lp = LaunchPage(self.driver)
        self.utils = Utils()

    """
    NOTE:
    When we use autouse=True the method will be automatically called,
    prior to the test methods
    
    """

    # @data(("New Delhi", "Mumbai", "28-03-2026", "1 Stop"), ("BLR", "NYC", "28-03-2026", "2 Stops"))
    # @unpack

    # # using JSON
    # @file_data("../testdata/testdata.json")

    # using YAML
    #@file_data("../testdata/testyml.yaml")

    # Using Excel
    # @data(*Utils.read_data_from_excel("C:\\Users\\fathi\\Documents\\python-selenium\\TestFrameworkDemo\\testdata\\testdatax.xlsx", "Sheet1"))
    # @unpack

    # Using CSV file
    @data(*Utils.read_data_from_csv("C:\\Users\\fathi\\Documents\\python-selenium\\TestFrameworkDemo\\testdata\\testdatacsv.csv"))
    @unpack
    def test_search_flights(self, depart_loc, des_loc,  depart_date, n_stops ):
        # Launching browser and opening the travel website
        # lp = LaunchPage(self.driver) (moved the object creation to class_setup)

        # perform flight search (moved the code to page objects)
        # search_result = self.lp.search_flights("New Delhi", "Mumbai", "28-03-2026")
        search_result = self.lp.search_flights(depart_loc, des_loc, depart_date)


        # Wait for flight cards to appear on SAME page
        search_result.wait_for_flight_cards()

        """
        NOTE:

        Instead of creating the object for every page inside the test file,
        we can create the next page object inside the method that performs
        the navigation (linking method).

        In this case, the search_flights() method clicks the Search button
        and navigates to the SearchFlightsResultsPage. Therefore, it returns
        the SearchFlightsResultsPage object.

        This allows the test to directly use the returned page object
        without creating it again in the test file.
        """
        # sf = SearchFlightsResultsPage(self.driver)

        # Scroll page
        search_result.page_scroll()

        # Select the filter 1 stop
        search_result.filter_flights_by_stop(n_stops)

        # Get filtered flight cards
        cards = search_result.get_flight_cards()
        self.log.info("flights found :  %s", len(cards))

        # Convert UI text → integer
        expected_stops = int(n_stops.split()[0])

        # Validate stops
        # utils = Utils()
        self.utils.assert_stop_filter(cards, expected_stops)

# dex = DemoTestSearchAndVerifyFilter()
# dex.test_search_flights()




