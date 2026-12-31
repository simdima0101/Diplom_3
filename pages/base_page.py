import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from locators.base_page_locators import BasePageLocators

# Обычный drag_and_drop из Selenium на этом сайте не работает в Firefox.
# Поэтому скрипт сам отправляет странице события перетаскивания:
# взяли элемент, занесли над корзиной, отпустили.
DRAG_AND_DROP_SCRIPT = """
const source = arguments[0];
const target = arguments[1];
const options = {bubbles: true, cancelable: true, dataTransfer: new DataTransfer()};

source.dispatchEvent(new DragEvent('dragstart', options));
target.dispatchEvent(new DragEvent('dragenter', options));
target.dispatchEvent(new DragEvent('dragover', options));
target.dispatchEvent(new DragEvent('drop', options));
source.dispatchEvent(new DragEvent('dragend', options));
"""


class BasePage:

    def __init__(self, driver):
        self.driver = driver

    @allure.step("Открываем страницу {url}")
    def open_page(self, url):
        self.driver.get(url)

    @allure.step("Ждём, пока появится элемент {locator}")
    def wait_for_element(self, locator, timeout=15):
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))

    @allure.step("Ждём, пока скроются все элементы {locator}")
    def wait_for_all_elements_to_hide(self, locator, timeout=15):
        return WebDriverWait(self.driver, timeout).until(
            lambda driver: all(not element.is_displayed() for element in driver.find_elements(*locator))
        )

    @allure.step("Ждём, пока текст элемента {locator} станет не из списка {unwanted_texts}")
    def wait_for_text_not_in(self, locator, unwanted_texts, timeout=20):
        WebDriverWait(self.driver, timeout).until(
            lambda driver: driver.find_element(*locator).text not in unwanted_texts
        )

    @allure.step("Ждём, пока число в элементе {locator} станет больше {old_number}")
    def wait_for_number_to_increase(self, locator, old_number, timeout=20):
        self.wait_for_element(locator)
        WebDriverWait(self.driver, timeout).until(
            lambda driver: int(driver.find_element(*locator).text) > old_number
        )

    @allure.step("Ждём, пока откроется адрес {url}")
    def wait_for_url(self, url, timeout=15):
        WebDriverWait(self.driver, timeout).until(EC.url_to_be(url))

    @allure.step("Нажимаем на элемент {locator}")
    def click_on_element(self, locator, timeout=15):
        element = WebDriverWait(self.driver, timeout).until(EC.element_to_be_clickable(locator))
        element.click()

    @allure.step("Вводим текст в поле {locator}")
    def send_keys_to_element(self, locator, keys):
        self.wait_for_element(locator).send_keys(keys)

    @allure.step("Берём текст элемента {locator}")
    def get_element_text(self, locator):
        return self.wait_for_element(locator).text

    @allure.step("Перетаскиваем элемент {source_locator} на элемент {target_locator}")
    def drag_and_drop_element(self, source_locator, target_locator):
        source = self.wait_for_element(source_locator)
        target = self.wait_for_element(target_locator)
        self.driver.execute_script(DRAG_AND_DROP_SCRIPT, source, target)

    @allure.step("Берём адрес текущей страницы")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Ждём, пока закроются все окна")
    def wait_for_modal_to_close(self):
        # Окно гаснет плавно и ещё 0.3 секунды мешает кликам, поэтому ждём, пока исчезнет фон
        return self.wait_for_all_elements_to_hide(BasePageLocators.MODAL_OVERLAY)

    @allure.step("Нажимаем на «Конструктор»")
    def click_on_constructor(self):
        self.wait_for_modal_to_close()
        self.click_on_element(BasePageLocators.CONSTRUCTOR_LINK)

    @allure.step("Нажимаем на «Лента заказов»")
    def click_on_feed(self):
        self.wait_for_modal_to_close()
        self.click_on_element(BasePageLocators.FEED_LINK)
