import time

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from Framework.base.base_driver import BaseDriver
from Framework.pages.search_flights_results_page import SearchFlightResult


class LaunchPage(BaseDriver):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
    #Locators
    CLICK_DEPART = "//p[@title='New Delhi']"
    ENTER_DEPART = "//input[@type='text' and @id='input-with-icon-adornment']"
    SELECT_DEPART = "//span[text()='New Delhi']"
    CLICK_GOING_TO = "//p[@title='Mumbai']"
    ENTER_GOING_TO = "//input[@id='input-with-icon-adornment']"
    SELECT_GOING_TO = "//span[text()='Mumbai']"
    SEARCH = "//button[normalize-space()='Search']"

    def clickDepartField(self):
        return self.driver.find_element(By.XPATH, self.CLICK_DEPART)

    def getDepartFromField(self):
        return self.driver.find_element(By.XPATH, self.ENTER_DEPART)

    def getSelectedDepartFromField(self):
        return self.driver.find_element(By.XPATH, self.SELECT_DEPART)

    def clickGoingTo(self):
        return self.driver.find_element(By.XPATH, self.CLICK_GOING_TO)

    def getGoingToField(self):
        return self.driver.find_element(By.XPATH, self.ENTER_GOING_TO)

    def getSelectedGoingToField(self):
        return self.driver.find_element(By.XPATH, self.SELECT_GOING_TO)

    def clickSearch(self):
        return self.driver.find_element(By.XPATH, self.SEARCH)

    def enterDepartFromField(self, departlocation):
        self.clickDepartField().click()
        self.getDepartFromField().click()
        self.getDepartFromField().send_keys(departlocation)
        self.getSelectedDepartFromField().click()

    def enterGoingToField(self, goingtolocation):
        self.clickGoingTo().click()
        self.getGoingToField().send_keys(goingtolocation)
        self.getSelectedGoingToField().click()


    def clickSearchButton(self):
        self.clickSearch().click()

    def searchFlights(self, departlocation, goingtolocation):
        self.enterDepartFromField(departlocation)
        self.enterGoingToField(goingtolocation)
        self.clickSearchButton()
        # Select the filter having 1 stop
        search_flights_result = SearchFlightResult(self.driver)
        return search_flights_result