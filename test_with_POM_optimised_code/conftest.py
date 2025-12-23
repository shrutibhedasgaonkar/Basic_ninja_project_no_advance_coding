import pytest
from selenium import webdriver
from utilities import ReadConfigurations


@pytest.fixture
def setup(request):
    browser = ReadConfigurations.read_configurations("basic info", "browser")
    if browser == "chrome":
        driver = webdriver.Chrome()
    elif browser == "firefox":
        driver = webdriver.Firefox()
    elif browser == "edge":
        driver = webdriver.Edge()
    else:
        raise ValueError("Provide valid browser name:- chrome or firefox or edge")

    driver.maximize_window()
    app_url = ReadConfigurations.read_configurations("basic info", "url")
    driver.get(app_url)
    request.cls.driver = driver
    yield
    driver.quit()
