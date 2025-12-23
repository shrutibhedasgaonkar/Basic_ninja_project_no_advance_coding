from selenium.webdriver.common.by import By


class SearchPage:
    def __init__(self, driver):
        self.driver = driver

    HP_product_name_partial_link_text = "HP LP3065"
    no_product_message_xpath = "//input[@id = 'button-search']/following-sibling::p"

    def display_status_of_valid_product_name(self):
        return self.driver.find_element(By.PARTIAL_LINK_TEXT, self.HP_product_name_partial_link_text).is_displayed()

    def no_product_message(self):
        return self.driver.find_element(By.XPATH, self.no_product_message_xpath).text
