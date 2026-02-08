import allure
from pages.base_page import BasePage
from locators.profile_page_locators import ProfilePageLocators


class ProfilePage(BasePage):
    @allure.step("Открыть раздел 'История заказов'")
    def open_order_history(self):
        self.click(ProfilePageLocators.ORDER_HISTORY_SECTION, timeout=10)

    @allure.step("Выйти из аккаунта")
    def logout(self):
        btn = self.find_present(ProfilePageLocators.LOGOUT_BUTTON, timeout=20)
        self.scroll_to(btn)
        self.click(ProfilePageLocators.LOGOUT_BUTTON, timeout=20)
        self.wait_url_contains("/login", timeout=20)

    @allure.step("Проверить, что открыт профиль")
    def is_profile_opened(self):
        return self.is_visible(ProfilePageLocators.PROFILE_SECTION, timeout=10)