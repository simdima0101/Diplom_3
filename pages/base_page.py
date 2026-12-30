import allure
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from locators.base_page_locators import BasePageLocators


class BasePage:

    def __init__(self, driver):
        self.driver = driver

    def open_page(self, url):
        self.driver.get(url)

    def wait_for_element(self, locator, timeout=15):
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))

    def wait_for_element_to_disappear(self, locator, timeout=15):
        return WebDriverWait(self.driver, timeout).until(EC.invisibility_of_element_located(locator))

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
        ActionChains(self.driver).drag_and_drop(source, target).perform()

    def wait_for_url(self, url, timeout=15):
        WebDriverWait(self.driver, timeout).until(EC.url_to_be(url))

    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Ждём, пока закроются все окна")
    def wait_for_modal_to_close(self):
        return self.wait_for_element_to_disappear(BasePageLocators.OPENED_MODAL)

    @allure.step("Нажимаем на «Конструктор»")
    def click_on_constructor(self):
        self.wait_for_modal_to_close()
        self.click_on_element(BasePageLocators.CONSTRUCTOR_LINK)

    @allure.step("Нажимаем на «Лента заказов»")
    def click_on_feed(self):
        self.wait_for_modal_to_close()
        self.click_on_element(BasePageLocators.FEED_LINK)
