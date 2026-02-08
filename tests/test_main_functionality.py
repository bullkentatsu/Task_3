import allure

from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.profile_page import ProfilePage


class TestMainFunctionality:

    @allure.title("Переход по клику на «Конструктор»")
    def test_open_constructor(self, driver):
        main = MainPage(driver)
        main.open_main()
        main.click_order_feed()
        main.click_constructor()
        assert driver.current_url.endswith("/")

    @allure.title("Переход по клику на «Лента заказов»")
    def test_open_order_feed(self, driver):
        main = MainPage(driver)
        main.open_main()
        main.click_order_feed()
        assert "/feed" in driver.current_url

    @allure.title("Если кликнуть на ингредиент, появится всплывающее окно с деталями")
    def test_ingredient_modal_opens(self, driver):
        main = MainPage(driver)
        main.open_main()
        main.click_ingredient_card()
        assert main.is_ingredient_modal_opened() is True

    @allure.title("Всплывающее окно закрывается кликом по крестику")
    def test_ingredient_modal_closes(self, driver):
        main = MainPage(driver)
        main.open_main()
        main.click_ingredient_card()
        main.close_modal()
        assert main.is_modal_closed() is True

    @allure.title("При добавлении ингредиента в заказ увеличивается каунтер данного ингредиента")
    def test_ingredient_counter_increases(self, driver):
        main = MainPage(driver)
        main.open_main()
        before = main.get_ingredient_counter()
        main.add_ingredient_to_order()
        after = main.get_ingredient_counter()
        assert after > before

    @allure.title("Залогиненный пользователь может оформить заказ")
    def test_authorized_user_can_make_order(self, driver, user):
        main = MainPage(driver)
        main.open_main()

        main.click_login_in_constructor()

        login = LoginPage(driver)
        login.login(user["email"], user["password"])

        main.click_personal_account()
        profile = ProfilePage(driver)
        assert profile.is_profile_opened() is True
        assert "/account/profile" in driver.current_url

        main.click_constructor()
        assert driver.current_url.endswith("/")

        main.add_ingredient_to_order()
        main.wait_make_order_button()
        main.click_make_order()
        main.wait_order_modal()

        order_number = main.get_order_number()
        assert order_number != ""