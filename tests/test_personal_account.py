import allure

from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.profile_page import ProfilePage


class TestPersonalAccount:

    @allure.title("Переход по клику на «Личный кабинет»")
    def test_open_personal_account(self, driver, user):
        main = MainPage(driver)
        main.open_main()
        main.click_personal_account()

        login = LoginPage(driver)
        login.login(user["email"], user["password"])

        main.close_any_modal_if_present()
        main.click_personal_account()
        assert "/account" in driver.current_url

    @allure.title("Переход в раздел «История заказов»")
    def test_open_order_history(self, driver, user):
        main = MainPage(driver)
        main.open_main()
        main.click_personal_account()

        login = LoginPage(driver)
        login.login(user["email"], user["password"])

        main.close_any_modal_if_present()
        main.click_personal_account()

        profile = ProfilePage(driver)
        profile.open_order_history()

        assert "/account/order-history" in driver.current_url

    @allure.title("Выход из аккаунта")
    def test_logout(self, driver, user):
        main = MainPage(driver)
        main.open_main()
        main.click_personal_account()

        login = LoginPage(driver)
        login.login(user["email"], user["password"])

        main.close_any_modal_if_present()
        main.click_personal_account()

        profile = ProfilePage(driver)
        profile.logout()

        assert "/login" in driver.current_url