from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from pages_with_POM_optimised_code.AccountPage import AccountPage


class LoginPage:
    def __init__(self, driver):
        self.driver = driver

    email_address_input_css_locator = "#input-email"
    password_input = "#input-password"
    login_button_CSS_locator = "input[value= 'Login']"
    invalid_username_input = "#input-email"
    warning_message_invalid_credential_CSS_selector = ".alert-dismissible"

    def verify_login_page_url(self):
        return self.driver.current_url

    def enter_email_address(self, email_address):
        self.driver.find_element(By.CSS_SELECTOR, self.email_address_input_css_locator).clear()
        self.driver.find_element(By.CSS_SELECTOR, self.email_address_input_css_locator).send_keys(email_address)

    def enter_password(self, password):
        self.driver.find_element(By.CSS_SELECTOR, self.password_input).clear()
        self.driver.find_element(By.CSS_SELECTOR, self.password_input).send_keys(password)

    def click_on_login_button(self):
        self.driver.find_element(By.CSS_SELECTOR, self.login_button_CSS_locator).click()
        return AccountPage(self.driver)

    def retrieve_warning_message_invalid_login_credential(self):
        error_message = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, self.warning_message_invalid_credential_CSS_selector))).text
        return error_message

    def login_to_application(self, email_address, password):
        self.enter_email_address(email_address)
        self.enter_password(password)
        return self.click_on_login_button()



