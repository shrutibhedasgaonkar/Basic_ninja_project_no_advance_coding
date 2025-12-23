from selenium.webdriver.common.by import By
from pages_with_POM_optimised_code.AccountSuccessPage import AccountSuccessPage


class RegisterPage:
    input_first_name_css = "#input-firstname"
    input_last_name_css = "#input-lastname"
    input_email_address_css = "#input-email"
    input_telephone_number_css = "#input-telephone"
    input_password_css = "input[name = 'password']"
    input_confirm_password_css = "input[name = 'confirm']"
    yes_radio_btn_newsletter_subscribe_xpath = "//input[@name = 'newsletter'][@value = '1']"
    privacy_policy_name = "agree"
    continue_button_css = "input[value = 'Continue']"
    duplicate_email_address_error_msg_css = ".alert.alert-danger.alert-dismissible"

    def __init__(self, driver):
        self.driver = driver

    def verify_first_name_text(self):
        return self.driver.find_element(By.CSS_SELECTOR, self.input_first_name_css).is_displayed()

    def enter_first_name(self, first_name):
        self.driver.find_element(By.CSS_SELECTOR, self.input_first_name_css).send_keys(first_name)

    def enter_last_name(self, last_name):
        self.driver.find_element(By.CSS_SELECTOR, self.input_last_name_css).send_keys(last_name)

    def enter_email_address(self, email_address):
        self.driver.find_element(By.CSS_SELECTOR, self.input_email_address_css).send_keys(email_address)

    def enter_telephone_number(self, telephone_num):
        self.driver.find_element(By.CSS_SELECTOR, self.input_telephone_number_css).send_keys(telephone_num)

    def enter_password(self, input_password):
        self.driver.find_element(By.CSS_SELECTOR, self.input_password_css).send_keys(input_password)

    def confirm_password_input(self, confirm_password):
        self.driver.find_element(By.CSS_SELECTOR, self.input_confirm_password_css).send_keys(confirm_password)

    def click_on_yes_radio_btn_newsletter_subscribe(self):
        self.driver.find_element(By.XPATH, self.yes_radio_btn_newsletter_subscribe_xpath).click()

    def click_agree_privacy_policy_(self):
        self.driver.find_element(By.NAME, self.privacy_policy_name).click()

    def click_continue_button(self):
        self.driver.find_element(By.CSS_SELECTOR, self.continue_button_css).click()
        return AccountSuccessPage(self.driver)

    def duplicate_email_address_error_message(self):
        return self.driver.find_element(By.CSS_SELECTOR, self.duplicate_email_address_error_msg_css).text

    def create_account(self, first_name, last_name, email_address, telephone_num, input_password, confirm_password,
                       radio_value):
        self.enter_first_name(first_name)
        self.enter_last_name(last_name)
        self.enter_email_address(email_address)
        self.enter_telephone_number(telephone_num)
        self.enter_password(input_password)
        self.confirm_password_input(confirm_password)
        if radio_value == "yes":
            self.click_on_yes_radio_btn_newsletter_subscribe()
        self.click_agree_privacy_policy_()

        return self.click_continue_button()


