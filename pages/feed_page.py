import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from locators.feed_page_locators import FeedPageLocators


class FeedPage(BasePage):
    URL = "https://stellarburgers.education-services.ru/feed"

    @allure.step("Открыть ленту заказов")
    def open_feed(self):
        self.open(self.URL)

    @allure.step("Клик по первому заказу в ленте")
    def click_first_order(self):
        self.click(FeedPageLocators.ORDER_CARD, timeout=15)

    @allure.step("Проверить, что модалка заказа открыта")
    def is_order_modal_opened(self):
        try:
            WebDriverWait(self.driver, 15).until(
                EC.presence_of_element_located(FeedPageLocators.ORDER_MODAL)
            )
            return True
        except Exception:
            return False

    def get_all_time_counter(self):
        return int(self.get_text(FeedPageLocators.ALL_TIME_COUNTER, timeout=10))

    def get_today_counter(self):
        return int(self.get_text(FeedPageLocators.TODAY_COUNTER, timeout=10))

    @allure.step("Дождаться увеличения счетчика")
    def wait_counter_increase(self, counter_getter: str, before: int, timeout: int = 30):
        def _increased(driver):
            current = getattr(self, counter_getter)()
            return current > before

        WebDriverWait(self.driver, timeout).until(_increased)

    @allure.step("Дождаться появления номера заказа в ленте")
    def wait_order_in_feed(self, order_number: str):
        expected = order_number
        if expected.isdigit() and len(expected) == 6:
            expected = f"0{expected}"

        WebDriverWait(self.driver, 30).until(
            lambda d: expected in d.page_source or f"#{expected}" in d.page_source
        )

    def get_orders_numbers(self) -> str:
        return self.driver.page_source

    @allure.step("Дождаться, что номер заказа появился в разделе «В работе»")
    def is_order_in_work(self, order_number: str) -> bool:
        expected = order_number
        if expected.isdigit() and len(expected) == 6:
            expected = f"0{expected}"

        try:
            WebDriverWait(self.driver, 30).until(
                EC.text_to_be_present_in_element(FeedPageLocators.IN_WORK_CONTAINER, expected)
            )
            return True
        except Exception:
            return False