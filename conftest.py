import pytest
import requests
from selenium import webdriver
from data import Urls
from helpers import generate_user_data
from pages.login_page import LoginPage
from pages.main_page import MainPage


@pytest.fixture(params=['chrome', 'firefox'])
def driver(request):
    """Каждый тест запускается два раза: в Chrome и в Firefox."""
    if request.param == 'chrome':
        options = webdriver.ChromeOptions()
        # Чтобы видеть окно браузера, закомментируй строку с headless
        options.add_argument('--headless=new')
        driver = webdriver.Chrome(options=options)
    else:
        options = webdriver.FirefoxOptions()
        options.add_argument('--headless')
        driver = webdriver.Firefox(options=options)

    driver.set_window_size(1920, 1080)
    MainPage(driver).open_main_page()

    yield driver

    driver.quit()


@pytest.fixture
def user():
    """Создаёт пользователя через API, а после теста удаляет его."""
    user_data = generate_user_data()
    response = requests.post(Urls.API_REGISTER, json=user_data)
    token = response.json()['accessToken']

    yield user_data

    requests.delete(Urls.API_USER, headers={"Authorization": token})


@pytest.fixture
def logged_in_driver(driver, user):
    """Открывает сайт и входит под созданным пользователем."""
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login(user["email"], user["password"])
    return driver
