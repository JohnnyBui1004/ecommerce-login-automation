import pytest
from utils.driver_factory import get_driver
from utils.config import BASE_URL
from pages.login_page import LoginPage


@pytest.fixture
def driver():
    driver = get_driver()
    driver.get(BASE_URL)
    yield driver
    driver.quit()


def test_login_success(driver):
    page = LoginPage(driver)
    page.login("tomsmith", "SuperSecretPassword!")
    assert "You logged into a secure area!" in page.get_flash_message()


def test_login_invalid_password(driver):
    page = LoginPage(driver)
    page.login("tomsmith", "wrongpassword")
    assert "Your password is invalid!" in page.get_flash_message()


def test_login_invalid_username(driver):
    page = LoginPage(driver)
    page.login("wronguser", "SuperSecretPassword!")
    assert "Your username is invalid!" in page.get_flash_message()
