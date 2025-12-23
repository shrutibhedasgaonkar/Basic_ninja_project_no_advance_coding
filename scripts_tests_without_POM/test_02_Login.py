from datetime import datetime
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


@pytest.mark.usefixtures("setup")
class TestLogin:
    def test_login_with_correct_credential(self):
        self.driver.find_element(By.CSS_SELECTOR, ".fa-user").click()
        self.driver.find_element(By.LINK_TEXT, "Login").click()
        assert "/login" in self.driver.current_url

        self.driver.find_element(By.CSS_SELECTOR, "#input-email").send_keys("test87@gmail.com")
        self.driver.find_element(By.CSS_SELECTOR, "#input-password").send_keys("Test@123")
        self.driver.find_element(By.CSS_SELECTOR, "input[value= 'Login']").click()

        WebDriverWait(self.driver, 10)
        assert self.driver.find_element(By.LINK_TEXT, "Edit your account information").is_displayed()

    def test_login_with_incorrect_credential(self):
        self.driver.find_element(By.CSS_SELECTOR, ".fa-user").click()
        self.driver.find_element(By.LINK_TEXT, "Login").click()
        assert "/login" in self.driver.current_url

        self.driver.find_element(By.CSS_SELECTOR, "#input-email").send_keys("wrong_" + self.test_email)
        self.driver.find_element(By.CSS_SELECTOR, "#input-password").send_keys("Test@123")
        self.driver.find_element(By.CSS_SELECTOR, "input[value= 'Login']").click()

        wait_error_message = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, ".alert-dismissible")))
        error_message = wait_error_message.text
        print("run_time_error_message is ", error_message)
        assert "Warning: No match for E-Mail Address and/or Password." in error_message

    """To create new invalid email to test"""

    @staticmethod
    def generate_email_with_time_stamp():
        base_user = "user"
        domain = "@example.com"
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        return f"{base_user}_{timestamp}{domain}"

    test_email = generate_email_with_time_stamp()
