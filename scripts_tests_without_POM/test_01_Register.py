import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from scripts_tests_without_POM.test_02_Login import TestLogin


@pytest.mark.usefixtures("setup")
class TestRegister:
    def test_register_with_mandatory_fields(self):
        self.driver.find_element(By.CSS_SELECTOR, ".fa-user").click()
        self.driver.find_element(By.LINK_TEXT, "Register").click()
        assert self.driver.find_element(By.CSS_SELECTOR, "#input-firstname").is_displayed()

        self.driver.find_element(By.CSS_SELECTOR, "#input-firstname").send_keys("TestFirst")
        self.driver.find_element(By.CSS_SELECTOR, "#input-lastname").send_keys("TestLast")
        self.driver.find_element(By.CSS_SELECTOR, "#input-email").send_keys(TestLogin.test_email)
        self.driver.find_element(By.CSS_SELECTOR, "#input-telephone").send_keys("12234567")

        WebDriverWait(self.driver, 10)
        self.driver.find_element(By.CSS_SELECTOR, "input[name = 'password']").send_keys("Test@123")
        self.driver.find_element(By.CSS_SELECTOR, "input[name = 'confirm']").send_keys("Test@123")

        self.driver.find_element(By.NAME, "agree").click()
        self.driver.find_element(By.CSS_SELECTOR, "input[value = 'Continue']").click()
        WebDriverWait(self.driver, 10)
        assert self.driver.find_element(By.CSS_SELECTOR, "div[id = 'content'] h1").is_displayed()
        success_message = "Your Account Has Been Created!"
        assert success_message == self.driver.find_element(By.CSS_SELECTOR, "div[id = 'content'] h1").text

        wait_for_continue_btn = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.LINK_TEXT, "Continue")))
        wait_for_continue_btn.click()
        assert self.driver.find_element(By.LINK_TEXT, "Edit your account information").is_displayed()

        self.driver.find_element(By.LINK_TEXT, "Edit your account information").click()
        email_id_value = self.driver.find_element(By.CSS_SELECTOR, "#input-email").get_attribute("value")
        print("from method", TestLogin.test_email)
        print("current email id is", email_id_value)
        assert TestLogin.test_email == email_id_value

    def test_register_all_fields(self):
        self.driver.find_element(By.CSS_SELECTOR, ".fa-user").click()
        self.driver.find_element(By.LINK_TEXT, "Register").click()
        assert self.driver.find_element(By.CSS_SELECTOR, "#input-firstname").is_displayed()

        self.driver.find_element(By.CSS_SELECTOR, "#input-firstname").send_keys("TestFirst")
        self.driver.find_element(By.CSS_SELECTOR, "#input-lastname").send_keys("TestLast")
        self.driver.find_element(By.CSS_SELECTOR, "#input-email").send_keys(TestLogin.generate_email_with_time_stamp())
        self.driver.find_element(By.CSS_SELECTOR, "#input-telephone").send_keys("12234567")

        WebDriverWait(self.driver, 10)
        self.driver.find_element(By.CSS_SELECTOR, "input[name = 'password']").send_keys("Test@123")
        self.driver.find_element(By.CSS_SELECTOR, "input[name = 'confirm']").send_keys("Test@123")
        self.driver.find_element(By.XPATH, "//input[@name = 'newsletter'][@value = '1']").click()

        self.driver.find_element(By.NAME, "agree").click()
        self.driver.find_element(By.CSS_SELECTOR, "input[value = 'Continue']").click()
        # Wait for success heading on account success page
        success_h1 = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "div#content h1")))
        assert success_h1.text == "Your Account Has Been Created!"

        # Click the Continue link on the success page to go to My Account
        continue_link = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable((By.LINK_TEXT, "Continue")))
        continue_link.click()

        # Now assert My Account page link
        my_account_link = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.LINK_TEXT, "Edit your account information"))
        )
        assert my_account_link.is_displayed()

    def test_register_with_duplicate_email_id(self):
        self.driver.find_element(By.CSS_SELECTOR, ".fa-user").click()
        self.driver.find_element(By.LINK_TEXT, "Register").click()
        self.driver.find_element(By.CSS_SELECTOR, "#input-firstname").send_keys("TestFirst")
        self.driver.find_element(By.CSS_SELECTOR, "#input-lastname").send_keys("TestLast")
        self.driver.find_element(By.CSS_SELECTOR, "#input-email").send_keys("user_20251211213451@example.com")
        self.driver.find_element(By.CSS_SELECTOR, "#input-telephone").send_keys("12234567")

        WebDriverWait(self.driver, 10)
        self.driver.find_element(By.CSS_SELECTOR, "input[name = 'password']").send_keys("Test@123")
        self.driver.find_element(By.CSS_SELECTOR, "input[name = 'confirm']").send_keys("Test@123")
        self.driver.find_element(By.XPATH, "//input[@name = 'newsletter'][@value = '1']").click()

        self.driver.find_element(By.NAME, "agree").click()
        self.driver.find_element(By.CSS_SELECTOR, "input[value = 'Continue']").click()

        self.driver.find_element(By.CSS_SELECTOR, ".alert.alert-danger.alert-dismissible")
