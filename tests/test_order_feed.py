import allure
import pytest

from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.profile_page import ProfilePage
from pages.feed_page import FeedPage


def create_order_via_constructor_login(driver, user) -> str:
    main = MainPage(driver)
    main.open_main()

    main.click_login_in_constructor()

    login = LoginPage(driver)
    login.login(user["email"], user["password"])

    main.click_personal_account()
    profile = ProfilePage(driver)
    assert profile.is_profile_opened() is True

    main.click_constructor()

    main.add_ingredient_to_order()
    main.wait_make_order_button()
    main.click_make_order()
    main.wait_order_modal()

    return main.get_order_number()


class TestOrderFeed:

    @allure.title("Если кликнуть на заказ, откроется всплывающее окно с деталями")
    def test_order_modal_opens_by_click(self, driver):
        feed = FeedPage(driver)
        feed.open_feed()
        feed.click_first_order()
        assert feed.is_order_modal_opened() is True

    @allure.title("Заказы пользователя из «История заказов» отображаются на странице «Лента заказов»")
    def test_user_orders_visible_in_feed(self, driver, user):
        order_number = create_order_via_constructor_login(driver, user)

        main = MainPage(driver)
        main.open_main()
        main.click_personal_account()

        profile = ProfilePage(driver)
        profile.open_order_history()
        assert "/account/order-history" in driver.current_url

        feed = FeedPage(driver)
        feed.open_feed()
        feed.wait_order_in_feed(order_number)

        numbers = feed.get_orders_numbers()

        expected = order_number
        if expected.isdigit() and len(expected) == 6:
            expected = f"0{expected}"

        assert expected in numbers or f"#{expected}" in numbers

    @pytest.mark.parametrize("counter_getter", ["get_all_time_counter", "get_today_counter"])
    @allure.title("При создании нового заказа счётчик увеличивается")
    def test_counters_increase(self, driver, user, counter_getter):
        feed = FeedPage(driver)
        feed.open_feed()
        before = getattr(feed, counter_getter)()

        create_order_via_constructor_login(driver, user)

        feed.open_feed()
        feed.wait_counter_increase(counter_getter, before, timeout=30)
        after = getattr(feed, counter_getter)()
        assert after > before

    @allure.title("После оформления заказа его номер появляется в разделе «В работе»")
    def test_order_number_appears_in_work(self, driver, user):
        order_number = create_order_via_constructor_login(driver, user)

        feed = FeedPage(driver)
        feed.open_feed()
        assert feed.is_order_in_work(order_number) is True