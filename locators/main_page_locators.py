from selenium.webdriver.common.by import By


class MainPageLocators:
    CONSTRUCTOR_HEADER = (By.XPATH, "//h1[text()='Соберите бургер']")
    # Карточку булки находим по названию в атрибуте alt её картинки, а счётчик - внутри этой карточки
    INGREDIENT = (By.XPATH, "//a[.//img[@alt='Краторная булка N-200i']]")
    INGREDIENT_COUNTER = (
        By.XPATH,
        "//a[.//img[@alt='Краторная булка N-200i']]//p[contains(@class, 'counter_counter__num')]"
    )
    BASKET = (By.XPATH, "//ul[contains(@class, 'BurgerConstructor_basket__list')]")
    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")

    # Всплывающие окна
    INGREDIENT_DETAILS_HEADER = (By.XPATH, "//h2[text()='Детали ингредиента']")
    ORDER_NUMBER = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]//h2")
    CLOSE_MODAL_BUTTON = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]//button")
