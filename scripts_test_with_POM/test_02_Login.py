from datetime import datetime
import pytest
from selenium.webdriver.support.wait import WebDriverWait
from pages.AccountPage import AccountPage
from pages.HomePage import HomePage
from pages.LoginPage import LoginPage
from utilities.generate_test_data import generate_email_with_time_stamp


@pytest.mark.usefixtures("setup")
class TestLogin:
    def test_login_with_correct_credential(self):
        my_account_click = HomePage(self.driver)
        my_account_click.click_my_account_icon()
        my_account_click.click_on_login_option()

        login_page = LoginPage(self.driver)
        assert "/login" in login_page.verify_login_page_url()

        login_page.enter_email_address("test87@gmail.com")
        login_page.enter_password("Test@123")
        login_page.click_on_login_button()

        WebDriverWait(self.driver, 10)
        account_page = AccountPage(self.driver)
        assert account_page.verify_edit_information_text_display()

    def test_login_with_invalid_email_address(self):
        my_account_click = HomePage(self.driver)
        my_account_click.click_my_account_icon()
        my_account_click.click_on_login_option()

        login_page = LoginPage(self.driver)
        assert "/login" in login_page.verify_login_page_url()

        email = generate_email_with_time_stamp()
        login_page.enter_email_address(email)
        login_page.enter_password("Test@123")
        login_page.click_on_login_button()

        warning_message = login_page.retrieve_warning_message_invalid_login_credential()
        print("run_time_error_message is ", warning_message)
        assert "Warning: No match for E-Mail Address and/or Password." in warning_message

    def test_login_with_invalid_password(self):
        my_account_click = HomePage(self.driver)
        my_account_click.click_my_account_icon()
        my_account_click.click_on_login_option()

        login_page = LoginPage(self.driver)
        assert "/login" in login_page.verify_login_page_url()

        login_page.enter_email_address("test87@gmail.com")
        login_page.enter_password("wrong_pwd@123")
        login_page.click_on_login_button()

        warning_message = login_page.retrieve_warning_message_invalid_login_credential()
        print("run_time_error_message is ", warning_message)
        assert "Warning: No match for E-Mail Address and/or Password." in warning_message

    def test_login_with_blank_credentials(self):
        my_account_click = HomePage(self.driver)
        my_account_click.click_my_account_icon()
        my_account_click.click_on_login_option()

        login_page = LoginPage(self.driver)
        assert "/login" in login_page.verify_login_page_url()

        login_page.enter_email_address("")
        login_page.enter_password("")
        login_page.click_on_login_button()

        warning_message = login_page.retrieve_warning_message_invalid_login_credential()
        print("run_time_error_message is ", warning_message)
        assert "Warning: No match for E-Mail Address and/or Password." in warning_message

    """To create new invalid email to test"""

