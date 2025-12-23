import pytest
from pages_with_POM_optimised_code.HomePage import HomePage
# from pages_with_POM_optimised_code.SearchPage import SearchPage


@pytest.mark.usefixtures("setup")
class TestSearch:
    def test_search_a_valid_product(self):
        home_page = HomePage(self.driver)
        search_page = home_page.search_a_product("HP")
        # home_page.enter_text_in_search_field("HP") -> above line is further optimised for these 2 lines
        # search_page = home_page.click_on_search_button()
        assert search_page.display_status_of_valid_product_name()

    def test_search_invalid_product(self):
        home_page = HomePage(self.driver)
        search_page = home_page.search_a_product("Honda")
        # home_page.enter_text_in_search_field("Honda")-> above line is further optimised for these 2 lines
        # search_page = home_page.click_on_search_button()
        run_time_message = search_page.no_product_message()
        expected_text = "There is no product that matches the search criteria."
        assert expected_text == run_time_message

    def test_search_without_entering_any_product_name(self):
        home_page = HomePage(self.driver)
        search_page = home_page.click_on_search_button()
        expected_text = "There is no product that matches the search criteria."
        run_time_message = search_page.no_product_message()
        assert expected_text == run_time_message
