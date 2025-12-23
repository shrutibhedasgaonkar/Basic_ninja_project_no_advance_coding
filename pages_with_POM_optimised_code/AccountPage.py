from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class AccountPage:
    def __init__(self, driver):
        self.driver = driver

    edit_your_information_xpath = "//a[contains(@href, 'route=account/edit')]"

    def verify_edit_information_text_display(self):
        link = WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located((By.XPATH, self.edit_your_information_xpath))
            ).is_displayed()
        return link
    
    def click_on_edit_information_link(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.edit_your_information_xpath))
        ).click()
