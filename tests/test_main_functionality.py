import allure
from data import Urls
from pages.feed_page import FeedPage
from pages.main_page import MainPage


class TestMainFunctionality:

    @allure.title("Переход по клику на «Конструктор»")
    def test_go_to_constructor(self, driver):
        main_page = MainPage(driver)
        main_page.click_on_feed()
        main_page.wait_for_url(Urls.FEED_PAGE)

        main_page.click_on_constructor()

        assert main_page.is_constructor_header_visible()
        assert main_page.get_current_url() == Urls.MAIN_PAGE

    @allure.title("Переход по клику на «Лента заказов»")
    def test_go_to_feed(self, driver):
        feed_page = FeedPage(driver)

        feed_page.click_on_feed()

        assert feed_page.is_feed_header_visible()
        assert feed_page.get_current_url() == Urls.FEED_PAGE

    @allure.title("По клику на ингредиент появляется окно с деталями")
    def test_open_ingredient_details(self, driver):
        main_page = MainPage(driver)

        main_page.click_on_ingredient()

        assert main_page.is_ingredient_details_visible()

    @allure.title("Окно с деталями закрывается по клику на крестик")
    def test_close_ingredient_details(self, driver):
        main_page = MainPage(driver)
        main_page.click_on_ingredient()
        main_page.is_ingredient_details_visible()

        main_page.close_modal()

        assert main_page.wait_for_modal_to_close()

    @allure.title("При добавлении ингредиента в заказ его счётчик увеличивается")
    def test_ingredient_counter_increases(self, driver):
        main_page = MainPage(driver)
        counter_before = main_page.get_ingredient_counter()

        main_page.add_ingredient_to_order()

        assert main_page.get_ingredient_counter() > counter_before
