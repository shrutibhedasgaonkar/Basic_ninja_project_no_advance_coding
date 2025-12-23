from selenium.webdriver.common.by import By
from pages_with_POM_optimised_code.RegisterPage import RegisterPage


class HomePage:
    def __init__(self, driver):
        self.driver = driver

    my_account_icon_css_selector = ".fa-user"
    login_option_link_text = "Login"
    register_option_link_text = "Register"

    def click_on_register_option(self):
        self.driver.find_element(By.LINK_TEXT, self.register_option_link_text).click()

    def click_my_account_icon(self):
        self.driver.find_element(By.CSS_SELECTOR, self.my_account_icon_css_selector).click()

    def click_on_login_option(self):
        self.driver.find_element(By.LINK_TEXT, self.login_option_link_text).click()

    search_box_field_name = "search"
    search_button_CSS = ".btn-default.btn-lg"

    def enter_text_in_search_field(self, product_name):
        self.driver.find_element(By.NAME, self.search_box_field_name).clear()
        self.driver.find_element(By.NAME, self.search_box_field_name).send_keys(product_name)

    def click_on_search_button(self):
        self.driver.find_element(By.CSS_SELECTOR,self.search_button_CSS).click()





