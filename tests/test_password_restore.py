import allure

from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.forgot_password_page import ForgotPasswordPage
from pages.reset_password_page import ResetPasswordPage


class TestPasswordRestore:

    @allure.title("Переход на страницу восстановления пароля по кнопке «Восстановить пароль»")
    def test_open_forgot_password_page(self, driver):
        main = MainPage(driver)
        main.open_main()
        main.click_personal_account()

        login = LoginPage(driver)
        login.click_forgot_password()

        assert "/forgot-password" in driver.current_url

    @allure.title("Ввод почты и клик по кнопке «Восстановить»")
    def test_type_email_and_click_restore(self, driver):
        main = MainPage(driver)
        main.open_main()
        main.click_personal_account()

        login = LoginPage(driver)
        login.click_forgot_password()

        forgot = ForgotPasswordPage(driver)
        forgot.type_email("test@test.ru")
        forgot.click_restore()

        assert "/forgot-password" in driver.current_url

    @allure.title("Клик показать/скрыть пароль делает поле активным")
    def test_password_toggle_makes_field_active(self, driver):
        main = MainPage(driver)
        main.open_main()
        main.click_personal_account()

        login = LoginPage(driver)
        login.click_forgot_password()

        forgot = ForgotPasswordPage(driver)
        forgot.type_email("test@test.ru")
        forgot.click_restore()

        reset = ResetPasswordPage(driver)
        reset.click_password_toggle()

        assert reset.is_password_field_active() is True
