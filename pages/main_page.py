import allure
import re
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):
    URL = "https://stellarburgers.education-services.ru/"

    @allure.step("Открыть главную страницу")
    def open_main(self):
        self.open(self.URL)

    @allure.step("Перейти в личный кабинет")
    def click_personal_account(self):
        self.click(MainPageLocators.PERSONAL_ACCOUNT_BUTTON, timeout=15)

    @allure.step("Перейти в «Конструктор»")
    def click_constructor(self):
        self.click(MainPageLocators.CONSTRUCTOR_TAB, timeout=15)

    @allure.step("Перейти в «Лента заказов»")
    def click_order_feed(self):
        self.click(MainPageLocators.ORDER_FEED_TAB, timeout=15)

    @allure.step("Кликнуть по ингредиенту (открыть детали)")
    def click_ingredient_card(self):
        self.click(MainPageLocators.INGREDIENT_CARD, timeout=15)

    @allure.step("Проверить, что модальное окно с деталями открылось")
    def is_ingredient_modal_opened(self) -> bool:
        self.find(MainPageLocators.MODAL_CONTENT, timeout=15)
        return True

    @allure.step("Закрыть модальное окно по крестику")
    def close_modal(self):
        self.click(MainPageLocators.MODAL_CLOSE_BUTTON, timeout=15)
        self.close_any_modal_if_present()

    @allure.step("Проверить, что модальное окно закрылось")
    def is_modal_closed(self) -> bool:
        self.wait_invisible(MainPageLocators.MODAL_CONTENT, timeout=10)
        return True

    @allure.step("Получить значение каунтера ингредиента")
    def get_ingredient_counter(self) -> int:
        elements = self.driver.find_elements(*MainPageLocators.INGREDIENT_COUNTER_NUM)
        if not elements:
            return 0
        return int(elements[0].text)

    @allure.step("Перетащить ингредиент в корзину")
    def add_ingredient_to_order(self):
        self.my_drag_and_drop(
            MainPageLocators.INGREDIENT_CARD,
            MainPageLocators.CONSTRUCTOR_BASKET_LIST
        )
        WebDriverWait(self.driver, 10).until(
            lambda d: d.find_elements(*MainPageLocators.LOGIN_IN_CONSTRUCTOR_BUTTON)
                      or d.find_elements(*MainPageLocators.MAKE_ORDER_BUTTON)
        )

    @allure.step("Нажать кнопку «Войти в аккаунт» в конструкторе")
    def click_login_in_constructor(self):
        self.click(MainPageLocators.LOGIN_IN_CONSTRUCTOR_BUTTON, timeout=20)

    @allure.step("Дождаться появления кнопки «Оформить заказ»")
    def wait_make_order_button(self):
        WebDriverWait(self.driver, 20).until(
            EC.visibility_of_element_located(MainPageLocators.MAKE_ORDER_BUTTON)
        )

    @allure.step("Нажать кнопку «Оформить заказ»")
    def click_make_order(self):
        self.click(MainPageLocators.MAKE_ORDER_BUTTON, timeout=20)

    @allure.step("Дождаться модального окна заказа")
    def wait_order_modal(self):
        WebDriverWait(self.driver, 30).until(
            EC.presence_of_element_located(MainPageLocators.ORDER_MODAL)
        )

    @allure.step("Получить реальный номер заказа (дождаться, пока 9999 сменится)")
    def get_order_number(self) -> str:
        def _real_number(driver):
            el = driver.find_element(*MainPageLocators.ORDER_NUMBER)
            text = el.text.strip()
            digits = re.sub(r"\D", "", text)

            if digits.startswith("9999"):
                return False

            if len(digits) >= 5:
                return digits

            return False

        return WebDriverWait(self.driver, 30).until(_real_number)