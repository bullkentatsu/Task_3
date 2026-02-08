import allure

from pages.base_page import BasePage
from locators.reset_password_locators import ResetPasswordLocators


class ResetPasswordPage(BasePage):
    @allure.step("Кликнуть на иконку показать/скрыть пароль")
    def click_password_toggle(self):
        self.click(ResetPasswordLocators.PASSWORD_TOGGLE_ICON)

    @allure.step("Проверить, что поле пароля стало активным (подсветка)")
    def is_password_field_active(self) -> bool:
        container = self.find(ResetPasswordLocators.PASSWORD_FIELD_CONTAINER)
        return "input_status_active" in container.get_attribute("class")
