from selenium.webdriver.common.by import By


class FeedPageLocators:
    FEED_HEADER = (By.XPATH, "//h1[text()='Лента заказов']")
    TOTAL_COUNTER = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p")
    TODAY_COUNTER = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p")
    # Вместо {} подставляется номер заказа.
    # Точка вместо text() берёт весь текст элемента: на сайте номер состоит из двух кусков, '0' и '7823'
    ORDER_IN_PROGRESS = (By.XPATH, "//ul[contains(@class, 'OrderFeed_orderListReady')]/li[.='{}']")
