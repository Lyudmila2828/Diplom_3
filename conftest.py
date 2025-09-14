import pytest
from selenium import webdriver

from data import BASE_URL, CREDENTIALS
from pages.auth_page import AuthPage
from pages.main_page import MainPage


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    if request.param == "chrome":
        driver = webdriver.Chrome()
        driver.set_window_size(1920, 1080)
        driver.get(BASE_URL)
    elif request.param == "firefox":
        driver = webdriver.Firefox()
        driver.set_window_size(1920, 1080)
        driver.get(BASE_URL)
    yield driver
    driver.quit()


@pytest.fixture()
def login(driver):
    auth_page = AuthPage(driver)
    main_page = MainPage(driver)
    main_page.wait_loading_page()
    main_page.click_login_link()
    auth_page.auth(CREDENTIALS["email"], CREDENTIALS["password"])
    return driver
