import time

from selenium.webdriver.common.by import By

from Framework.base.base_driver import BaseDriver


class SearchFlightResult(BaseDriver):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    SELECT_FILTER = "//p[normalize-space()='1']"

    def selectFilter(self):
        return self.driver.find_element(By.XPATH, self.SELECT_FILTER)

    def filter_flights(self):
        self.selectFilter().click()
        time.sleep(5)
