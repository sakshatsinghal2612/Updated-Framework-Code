import time
import pytest
import softest
from selenium.webdriver.common.by import By
from Framework.pages.search_flights_results_page import SearchFlightResult
from Framework.pages.yatra_launch_page import LaunchPage


@pytest.mark.usefixtures("setup")
class TestSearchAndVerifyFilter(softest.TestCase):
    driver = None
    wait = None

    @pytest.fixture(autouse=True)
    def class_setup(self):
        self.lp = LaunchPage(self.driver)

    def test_search_flight(self):
        # Launch the browser and open yatra
        self.driver.find_element(By.XPATH,'//*[@id="__next"]/div/div[1]/div[1]/div[2]/div/section[2]/span/img').click()
        # Provide going from location
        search_flight_result = self.lp.searchFlights("New Delhi", "Mumbai")
        time.sleep(35)
        search_flight_result.filter_flights()
        time.sleep(5)
        self.lp.page_scroll()

