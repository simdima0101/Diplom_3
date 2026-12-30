import allure
from selenium.webdriver.support.ui import WebDriverWait
from data import TEMPORARY_ORDER_NUMBER, Urls
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):

    @allure.step("Открываем главную страницу")
    def open_main_page(self):
        self.open_page(Urls.MAIN_PAGE)
        self.wait_for_element(MainPageLocators.INGREDIENT)
        self.wait_for_modal_to_close()

    @allure.step("Проверяем, что виден заголовок конструктора")
    def is_constructor_header_visible(self):
        return self.wait_for_element(MainPageLocators.CONSTRUCTOR_HEADER).is_displayed()

    @allure.step("Нажимаем на ингредиент")
    def click_on_ingredient(self):
        self.click_on_element(MainPageLocators.INGREDIENT)

    @allure.step("Проверяем, что открылось окно с деталями ингредиента")
    def is_ingredient_details_visible(self):
        return self.wait_for_element(MainPageLocators.INGREDIENT_DETAILS_HEADER).is_displayed()

    @allure.step("Закрываем окно крестиком")
    def close_modal(self):
        self.click_on_element(MainPageLocators.CLOSE_MODAL_BUTTON)

    @allure.step("Берём значение счётчика ингредиента")
    def get_ingredient_counter(self):
        return int(self.get_element_text(MainPageLocators.INGREDIENT_COUNTER))

    @allure.step("Перетаскиваем ингредиент в заказ")
    def add_ingredient_to_order(self):
        self.wait_for_modal_to_close()
        self.drag_and_drop_element(MainPageLocators.INGREDIENT, MainPageLocators.BASKET)

    @allure.step("Ждём настоящий номер заказа")
    def get_order_number(self):
        # Сначала в окне нет текста, потом появляется 9999 и только потом номер заказа
        WebDriverWait(self.driver, 20).until(
            lambda driver: self.get_element_text(MainPageLocators.ORDER_NUMBER)
            not in ['', TEMPORARY_ORDER_NUMBER]
        )
        return self.get_element_text(MainPageLocators.ORDER_NUMBER)

    @allure.step("Создаём заказ и возвращаем его номер")
    def create_order(self):
        self.add_ingredient_to_order()
        self.click_on_element(MainPageLocators.ORDER_BUTTON)
        order_number = self.get_order_number()
        self.close_modal()
        return order_number
