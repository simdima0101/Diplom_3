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

    def open_page(self, url):
        self.driver.get(url)

    def wait_for_element(self, locator, timeout=15):
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))

    def are_all_elements_hidden(self, locator):
        for element in self.driver.find_elements(*locator):
            if element.is_displayed():
                return False
        return True

    def click_on_element(self, locator, timeout=15):
        element = WebDriverWait(self.driver, timeout).until(EC.element_to_be_clickable(locator))
        element.click()

    def send_keys_to_element(self, locator, keys):
        self.wait_for_element(locator).send_keys(keys)

    def get_element_text(self, locator):
        return self.wait_for_element(locator).text

    def drag_and_drop_element(self, source_locator, target_locator):
        source = self.wait_for_element(source_locator)
        target = self.wait_for_element(target_locator)
        self.driver.execute_script(DRAG_AND_DROP_SCRIPT, source, target)

    def wait_for_url(self, url, timeout=15):
        WebDriverWait(self.driver, timeout).until(EC.url_to_be(url))

    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Ждём, пока закроются все окна")
    def wait_for_modal_to_close(self):
        # Окно гаснет плавно и ещё 0.3 секунды мешает кликам, поэтому ждём, пока исчезнет фон
        return WebDriverWait(self.driver, 15).until(
            lambda driver: self.are_all_elements_hidden(BasePageLocators.MODAL_OVERLAY)
        )

    @allure.step("Нажимаем на «Конструктор»")
    def click_on_constructor(self):
        self.wait_for_modal_to_close()
        self.click_on_element(BasePageLocators.CONSTRUCTOR_LINK)

    @allure.step("Нажимаем на «Лента заказов»")
    def click_on_feed(self):
        self.wait_for_modal_to_close()
        self.click_on_element(BasePageLocators.FEED_LINK)
