import pytest
from selenium.webdriver.support.wait import WebDriverWait
from pages_with_POM_optimised_code.AccountPage import AccountPage
from pages_with_POM_optimised_code.HomePage import HomePage
from utilities.generate_test_data import generate_email_with_time_stamp


@pytest.mark.usefixtures("setup")
class TestLogin:
    def test_login_with_correct_credential(self):
        homepage = HomePage(self.driver)
        login_page = homepage.navigate_to_login_page()
        # my_account_click.click_my_account_icon()              -> above line is optimised code for these 2 lines
        # login_page = my_account_click.click_on_login_option()
        assert "/login" in login_page.verify_login_page_url()

        account_page = login_page.login_to_application("test87@gmail.com", "Test@123")
        # login_page.enter_email_address("test87@gmail.com")        -> above line is optimised code for these 3 lines
        # login_page.enter_password("Test@123")
        # account_page = login_page.click_on_login_button()
        WebDriverWait(self.driver, 10)
        assert account_page.verify_edit_information_text_display()

    def test_login_with_invalid_email_address(self):
        homepage = HomePage(self.driver)
        login_page = homepage.navigate_to_login_page()
        # homepage.click_my_account_icon()              -> above line is optimised code for these 2 lines
        # login_page = homepage.click_on_login_option()

        email = generate_email_with_time_stamp()
        login_page.login_to_application(email, "Test@123")
        # login_page.enter_email_address(email)          -> above line is optimised code for these 3 lines
        # login_page.enter_password("Test@123")
        # login_page.click_on_login_button()

        warning_message = login_page.retrieve_warning_message_invalid_login_credential()
        print("run_time_error_message is ", warning_message)
        assert "Warning: No match for E-Mail Address and/or Password." in warning_message

    def test_login_with_invalid_password(self):
        homepage = HomePage(self.driver)
        login_page = homepage.navigate_to_login_page()
        # homepage.click_my_account_icon()              -> above line is optimised code for these 2 lines
        # login_page = homepage.click_on_login_option()
        assert "/login" in login_page.verify_login_page_url()

        login_page.login_to_application("test87@gmail.com", "wrong_pwd@123")
        # login_page.enter_email_address("test87@gmail.com")  -> above line is optimised code for these 3 lines
        # login_page.enter_password("wrong_pwd@123")
        # login_page.click_on_login_button()

        warning_message = login_page.retrieve_warning_message_invalid_login_credential()
        print("run_time_error_message is ", warning_message)
        assert "Warning: No match for E-Mail Address and/or Password." in warning_message

    def test_login_with_blank_credentials(self):
        homepage = HomePage(self.driver)
        login_page = homepage.navigate_to_login_page()
        # homepage.click_my_account_icon()
        # login_page = homepage.click_on_login_option()  # instead of this-> login_page = LoginPage(self.driver)

        assert "/login" in login_page.verify_login_page_url()

        login_page.login_to_application("", "")
        # login_page.enter_email_address("")
        # login_page.enter_password("")
        # login_page.click_on_login_button()

        warning_message = login_page.retrieve_warning_message_invalid_login_credential()
        print("run_time_error_message is ", warning_message)
        assert "Warning: No match for E-Mail Address and/or Password." in warning_message

    """To create new invalid email to test"""
