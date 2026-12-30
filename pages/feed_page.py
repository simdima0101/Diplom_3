import allure
from selenium.webdriver.support.ui import WebDriverWait
from locators.feed_page_locators import FeedPageLocators
from pages.base_page import BasePage


class FeedPage(BasePage):

    @allure.step("Проверяем, что виден заголовок ленты заказов")
    def is_feed_header_visible(self):
        return self.wait_for_element(FeedPageLocators.FEED_HEADER).is_displayed()

    @allure.step("Берём значение счётчика «Выполнено за всё время»")
    def get_total_counter(self):
        return int(self.get_element_text(FeedPageLocators.TOTAL_COUNTER))

    @allure.step("Берём значение счётчика «Выполнено за сегодня»")
    def get_today_counter(self):
        return int(self.get_element_text(FeedPageLocators.TODAY_COUNTER))

    @allure.step("Ждём, пока счётчик «Выполнено за всё время» станет больше {old_value}")
    def wait_for_total_counter_to_increase(self, old_value):
        WebDriverWait(self.driver, 20).until(lambda driver: self.get_total_counter() > old_value)

    @allure.step("Ждём, пока счётчик «Выполнено за сегодня» станет больше {old_value}")
    def wait_for_today_counter_to_increase(self, old_value):
        WebDriverWait(self.driver, 20).until(lambda driver: self.get_today_counter() > old_value)

    @allure.step("Проверяем, что заказ {order_number} есть в разделе «В работе»")
    def is_order_in_progress(self, order_number):
        # В ленте номер показан с нулём впереди: заказ 7823 выглядит как 07823
        by, locator = FeedPageLocators.ORDER_IN_PROGRESS
        return self.wait_for_element((by, locator.format(f'0{order_number}'))).is_displayed()
