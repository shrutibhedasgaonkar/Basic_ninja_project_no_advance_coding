import time
import pytest
from selenium.webdriver.support.wait import WebDriverWait
from pages_with_POM_optimised_code.HomePage import HomePage
from utilities.generate_test_data import generate_email_with_time_stamp


@pytest.mark.usefixtures("setup")
class TestRegister:
    def test_register_with_mandatory_fields(self):
        homepage = HomePage(self.driver)
        register = homepage.navigate_to_register_page()
        # homepage.click_my_account_icon()              -> above line is optimised code for these 2 lines
        # register = homepage.click_on_register_option()A
        time.sleep(10)

        account_success = register.create_account("Firstname", "Last_name", generate_email_with_time_stamp(),
                                                  "123456", "Test@12345", "Test@12345", "no")

        # register.enter_first_name("Firstname") -> above is optimised code
        # register.enter_last_name("Last_name")
        # email = generate_email_with_time_stamp()
        # register.enter_email_address(email)
        # register.enter_telephone_number("123456")
        # WebDriverWait(self.driver, 10)
        # register.enter_password("Test@12345")
        # register.confirm_password_input("Test@12345")
        # register.click_agree_privacy_policy_()
        # account_success = register.click_continue_button()

        time.sleep(5)
        assert account_success.verify_register_success_message()

        time.sleep(10)
        success_message = "Your Account Has Been Created!"
        assert success_message == account_success.verify_register_success_message()

        account_page = account_success.click_on_continue_button()
        time.sleep(5)
        assert account_page.verify_edit_information_text_display()

        # account_page.click_on_edit_information_link()
        # email_id_value = self.driver.find_element(By.CSS_SELECTOR, "#input-email").get_attribute("value")
        # print("from method", TestLogin.test_email)
        # print("current email id is", email_id_value)
        # assert TestLogin.test_email == email_id_value

    def test_register_all_fields(self):
        homepage = HomePage(self.driver)
        register = homepage.navigate_to_register_page()
        # homepage.click_my_account_icon()
        # register = homepage.click_on_register_option()
        time.sleep(10)

        account_success = register.create_account("Firstname", "Last_name", generate_email_with_time_stamp(),
                                                  "123456", "Test@123456", "Test@123456", "yes")

        # register.enter_first_name("Firstname")
        # register.enter_last_name("Last_name")
        # register.enter_email_address()
        # register.enter_telephone_number("123456")
        # WebDriverWait(self.driver, 10)
        # register.enter_password("Test@12345")
        # register.confirm_password_input("Test@12345")
        # register.click_on_yes_radio_btn_newsletter_subscribe()
        # register.click_agree_privacy_policy_()
        # account_success = register.click_continue_button()
        time.sleep(10)
        success_message = "Your Account Has Been Created!"
        assert success_message == account_success.verify_register_success_message()

        account_page = account_success.click_on_continue_button()
        time.sleep(10)
        assert account_page.verify_edit_information_text_display()

    def test_register_with_duplicate_email_id(self):
        homepage = HomePage(self.driver)
        register = homepage.navigate_to_register_page()
        # homepage.click_my_account_icon()
        # register = homepage.click_on_register_option()
        time.sleep(10)

        register.create_account("Firstname", "Last_name", "user_20251214221817@example.com",
                                "12345698", "Test@123456", "Test@123456", "no")

        time.sleep(10)
        actual_message = register.duplicate_email_address_error_message()
        assert "Warning: E-Mail Address is already registered!" in actual_message
