from selenium.webdriver.common.by import By


class MainPageLocators:
    CONSTRUCTOR_HEADER = (By.XPATH, "//h1[text()='Соберите бургер']")
    # Первый ингредиент в списке - булка
    INGREDIENT = (By.XPATH, "(//a[contains(@class, 'BurgerIngredient_ingredient')])[1]")
    INGREDIENT_COUNTER = (By.XPATH, "(//p[contains(@class, 'counter_counter__num')])[1]")
    BASKET = (By.XPATH, "//ul[contains(@class, 'BurgerConstructor_basket__list')]")
    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")

    # Всплывающие окна
    INGREDIENT_DETAILS_HEADER = (By.XPATH, "//h2[text()='Детали ингредиента']")
    ORDER_NUMBER = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]//h2")
    CLOSE_MODAL_BUTTON = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]//button")
