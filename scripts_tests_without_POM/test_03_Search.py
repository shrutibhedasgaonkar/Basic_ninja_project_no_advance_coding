import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By


@pytest.mark.usefixtures("setup")
class TestSearch:
    def test_search_a_valid_product(self):
        self.driver.find_element(By.CSS_SELECTOR, ".input-lg").send_keys("HP")
        self.driver.find_element(By.CSS_SELECTOR, ".btn-default.btn-lg").click()
        assert self.driver.find_element(By.PARTIAL_LINK_TEXT, "HP LP3065").is_displayed()

    def test_search_invalid_product(self):
        self.driver.find_element(By.CSS_SELECTOR, ".input-lg").send_keys("Honda")
        self.driver.find_element(By.CSS_SELECTOR, ".btn-default.btn-lg").click()
        expected_text = "There is no product that matches the search criteria."
        run_time_message = self.driver.find_element(By.XPATH, "//input[@id = 'button-search']/following-sibling::p").text
        assert expected_text == run_time_message

    def test_search_without_entering_any_product_name(self):
        self.driver.find_element(By.CSS_SELECTOR, ".btn-default.btn-lg").click()
        expected_text = "There is no product that matches the search criteria."
        run_time_message = self.driver.find_element(By.XPATH, "//input[@id = 'button-search']/following-sibling::p").text
        assert expected_text == run_time_message
