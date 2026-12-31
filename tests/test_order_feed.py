import allure
from pages.feed_page import FeedPage
from pages.main_page import MainPage


class TestOrderFeed:

    @allure.title("После нового заказа счётчик «Выполнено за всё время» увеличивается")
    def test_total_counter_increases(self, logged_in_driver):
        main_page = MainPage(logged_in_driver)
        feed_page = FeedPage(logged_in_driver)
        main_page.click_on_feed()
        counter_before = feed_page.get_total_counter()

        feed_page.click_on_constructor()
        main_page.create_order()
        main_page.click_on_feed()
        feed_page.wait_for_total_counter_to_increase(counter_before)

        assert feed_page.get_total_counter() > counter_before

    @allure.title("После нового заказа счётчик «Выполнено за сегодня» увеличивается")
    def test_today_counter_increases(self, logged_in_driver):
        main_page = MainPage(logged_in_driver)
        feed_page = FeedPage(logged_in_driver)
        main_page.click_on_feed()
        counter_before = feed_page.get_today_counter()

        feed_page.click_on_constructor()
        main_page.create_order()
        main_page.click_on_feed()
        feed_page.wait_for_today_counter_to_increase(counter_before)

        assert feed_page.get_today_counter() > counter_before

    @allure.title("После оформления номер заказа появляется в разделе «В работе»")
    def test_order_number_in_progress(self, logged_in_driver):
        main_page = MainPage(logged_in_driver)
        feed_page = FeedPage(logged_in_driver)

        order_number = main_page.create_order()
        main_page.click_on_feed()

        assert feed_page.is_order_in_progress(order_number)
