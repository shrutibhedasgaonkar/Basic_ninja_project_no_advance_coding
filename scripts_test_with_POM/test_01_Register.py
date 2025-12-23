import time

import pytest
from selenium.webdriver.support.wait import WebDriverWait
from pages.AccountPage import AccountPage
from pages.AccountSuccessPage import AccountSuccessPage
from pages.HomePage import HomePage
from pages.RegisterPage import RegisterPage
from utilities.generate_test_data import generate_email_with_time_stamp


@pytest.mark.usefixtures("setup")
class TestRegister:
    def test_register_with_mandatory_fields(self):
        my_account_click = HomePage(self.driver)
        my_account_click.click_my_account_icon()
        my_account_click.click_on_register_option()
        time.sleep(10)

        register = RegisterPage(self.driver)
        register.enter_first_name("Firstname")
        register.enter_last_name("Last_name")
        email = generate_email_with_time_stamp()
        register.enter_email_address(email)
        register.enter_telephone_number("123456")
        WebDriverWait(self.driver, 10)
        register.enter_password("Test@12345")
        register.confirm_password_input("Test@12345")
        register.click_agree_privacy_policy_()
        register.click_continue_button()
        time.sleep(10)
        account_success = AccountSuccessPage(self.driver)
        assert account_success.verify_register_success_message()

        WebDriverWait(self.driver, 10)
        success_message = "Your Account Has Been Created!"
        assert success_message == account_success.verify_register_success_message()

        account_success.click_on_continue_button()
        WebDriverWait(self.driver, 10)

        account_page = AccountPage(self.driver)
        assert account_page.verify_edit_information_text_display()

        # account_page.click_on_edit_information_link()
        # email_id_value = self.driver.find_element(By.CSS_SELECTOR, "#input-email").get_attribute("value")
        # print("from method", TestLogin.test_email)
        # print("current email id is", email_id_value)
        # assert TestLogin.test_email == email_id_value

    def test_register_all_fields(self):
        my_account_click = HomePage(self.driver)
        my_account_click.click_my_account_icon()
        my_account_click.click_on_register_option()
        time.sleep(10)
        register = RegisterPage(self.driver)

        register.enter_first_name("Firstname")
        register.enter_last_name("Last_name")
        email = generate_email_with_time_stamp()
        register.enter_email_address(email)
        register.enter_telephone_number("123456")
        WebDriverWait(self.driver, 10)
        register.enter_password("Test@12345")
        register.confirm_password_input("Test@12345")
        register.click_on_yes_radio_btn_newsletter_subscribe()
        register.click_agree_privacy_policy_()
        register.click_continue_button()
        time.sleep(10)
        account_success = AccountSuccessPage(self.driver)
        WebDriverWait(self.driver, 10)
        success_message = "Your Account Has Been Created!"
        assert success_message == account_success.verify_register_success_message()

        account_success.click_on_continue_button()
        WebDriverWait(self.driver, 10)

        account_page = AccountPage(self.driver)
        assert account_page.verify_edit_information_text_display()

    def test_register_with_duplicate_email_id(self):
        my_account_click = HomePage(self.driver)
        my_account_click.click_my_account_icon()
        my_account_click.click_on_register_option()
        time.sleep(10)
        register = RegisterPage(self.driver)

        register.enter_first_name("Firstname")
        register.enter_last_name("Last_name")
        register.enter_email_address("test871@gmail.com")
        register.enter_telephone_number("1234567")
        WebDriverWait(self.driver, 10)
        register.enter_password("Test@123457")
        register.confirm_password_input("Test@123457")
        register.click_agree_privacy_policy_()
        register.click_continue_button()
        time.sleep(10)
        actual_message = register.duplicate_email_address_error_message()
        assert "Warning: E-Mail Address is already registered!" in actual_message

