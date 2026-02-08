from selenium.webdriver.common.by import By


class MainPageLocators:
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//p[normalize-space()='Личный Кабинет']")
    CONSTRUCTOR_TAB = (By.XPATH, "//p[normalize-space()='Конструктор']")
    ORDER_FEED_TAB = (By.XPATH, "//a[@href='/feed']")

    INGREDIENT_CARD = (By.XPATH, "(//a[contains(@class,'BurgerIngredient_ingredient__')])[1]")

    MODAL_CONTENT = (By.XPATH, "//div[contains(@class,'Modal_modal__contentBox__')]")
    MODAL_CLOSE_BUTTON = (By.XPATH, "//button[contains(@class,'Modal_modal__close')]")

    INGREDIENT_COUNTER_NUM = (
        By.XPATH,
        "(//a[contains(@class,'BurgerIngredient_ingredient__')])[1]//p[contains(@class,'counter_counter__num__')]"
    )

    CONSTRUCTOR_BASKET_LIST = (By.XPATH, "//ul[contains(@class,'BurgerConstructor_basket__list__')]")
    LOGIN_IN_CONSTRUCTOR_BUTTON = (By.XPATH, "//button[normalize-space()='Войти в аккаунт']")
    MAKE_ORDER_BUTTON = (By.XPATH, "//button[normalize-space()='Оформить заказ']")

    ORDER_MODAL = (By.XPATH, "//section[contains(@class,'Modal_modal_opened')]")
    ORDER_NUMBER = (By.XPATH, "//section[contains(@class,'Modal_modal_opened')]//h2")