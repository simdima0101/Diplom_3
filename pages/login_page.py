import allure
from data import Urls
from locators.login_page_locators import LoginPageLocators
from pages.base_page import BasePage


class LoginPage(BasePage):

    @allure.step("Открываем страницу входа")
    def open_login_page(self):
        self.open_page(Urls.LOGIN_PAGE)
        self.wait_for_modal_to_close()

    @allure.step("Входим в аккаунт")
    def login(self, email, password):
        self.send_keys_to_element(LoginPageLocators.EMAIL_FIELD, email)
        self.send_keys_to_element(LoginPageLocators.PASSWORD_FIELD, password)
        # Окно загрузки может закрывать кнопку
        self.wait_for_modal_to_close()
        self.click_on_element(LoginPageLocators.LOGIN_BUTTON)
        self.wait_for_url(Urls.MAIN_PAGE)
