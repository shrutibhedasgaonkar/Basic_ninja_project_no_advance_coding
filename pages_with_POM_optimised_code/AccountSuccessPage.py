from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from pages_with_POM_optimised_code.AccountPage import AccountPage


class AccountSuccessPage:

    def __init__(self, driver):
        self.driver = driver

    account_creation_success_message_css = "div[id = 'content'] h1"
    continue_button_link_text = "Continue"

    def verify_register_success_message(self):
        return self.driver.find_element(By.CSS_SELECTOR, self.account_creation_success_message_css).text

    def click_on_continue_button(self):
        wait_for_continue_btn = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.LINK_TEXT, self.continue_button_link_text)))
        wait_for_continue_btn.click()
        return AccountPage(self.driver)



