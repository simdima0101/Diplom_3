from selenium.webdriver.common.by import By


class BasePageLocators:
    CONSTRUCTOR_LINK = (By.XPATH, "//p[text()='Конструктор']")
    FEED_LINK = (By.XPATH, "//p[text()='Лента Заказов']")
    # Любое открытое окно, в том числе окно загрузки
    OPENED_MODAL = (By.XPATH, "//*[contains(@class, 'Modal_modal_opened')]")
