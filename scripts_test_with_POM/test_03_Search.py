import pytest
from pages.HomePage import HomePage
from pages.SearchPage import SearchPage


@pytest.mark.usefixtures("setup")
class TestSearch:
    def test_search_a_valid_product(self):
        home_page = HomePage(self.driver)
        home_page.enter_text_in_search_field("HP")
        home_page.click_on_search_button()

        search_page = SearchPage(self.driver)
        assert search_page.display_status_of_valid_product_name()

    def test_search_invalid_product(self):
        home_page = HomePage(self.driver)
        home_page.enter_text_in_search_field("Honda")
        home_page.click_on_search_button()

        search_page = SearchPage(self.driver)
        run_time_message = search_page.no_product_message()
        expected_text = "There is no product that matches the search criteria."
        assert expected_text == run_time_message

    def test_search_without_entering_any_product_name(self):
        home_page = HomePage(self.driver)
        home_page.click_on_search_button()

        search_page = SearchPage(self.driver)
        expected_text = "There is no product that matches the search criteria."
        run_time_message = search_page.no_product_message()
        assert expected_text == run_time_message
