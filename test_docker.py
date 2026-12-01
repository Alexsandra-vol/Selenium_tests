import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--headless")

    driver = webdriver.Remote(
    command_executor="http://selenium:4444",
    options=options
    )

    yield driver
    driver.quit()
def test_docker(driver):
    driver.get("https://www.google.com")
    assert "Google" in driver.title