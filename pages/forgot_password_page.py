import allure

from pages.base_page import BasePage
from locators.forgot_password_locators import ForgotPasswordLocators


class ForgotPasswordPage(BasePage):
    @allure.step("Ввести email")
    def type_email(self, email: str):
        self.type(ForgotPasswordLocators.EMAIL_INPUT, email)

    @allure.step("Нажать кнопку «Восстановить»")
    def click_restore(self):
        self.click(ForgotPasswordLocators.RESTORE_BUTTON)
