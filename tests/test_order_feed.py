import allure

from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage


@allure.feature("Раздел «Лента заказов»")
class TestOrderFeed:
    @allure.step(
        "при создании нового заказа счётчик «Выполнено за всё время» увеличивается"
    )
    def test_order_feed_total_count(self, login, driver):
        main_page = MainPage(login)
        order_feed_page = OrderFeedPage(driver)
        main_page.wait_loading_page()
        main_page.click_order_feed_link()
        order_feed_page.wait_loading_page()
        orders_count = order_feed_page.get_total_orders()
        main_page.click_constructor_link()
        main_page.wait_loading_page()
        main_page.add_ingredient_to_cart(1)
        main_page.add_ingredient_to_cart(3)
        main_page.make_order()
        main_page.wait_loading_page()
        main_page.wait_loading_page()
        main_page.close_modal()
        main_page.wait_closing_modal()
        main_page.click_order_feed_link()
        order_feed_page.wait_loading_page()
        assert orders_count < order_feed_page.get_total_orders()

    @allure.step(
        "при создании нового заказа счётчик «Выполнено за сегодня» увеличивается"
    )
    def test_order_feed_today_count(self, login, driver):
        main_page = MainPage(login)
        order_feed_page = OrderFeedPage(driver)
        main_page.wait_loading_page()
        main_page.click_order_feed_link()
        order_feed_page.wait_loading_page()
        orders_count = order_feed_page.get_today_orders()
        main_page.click_constructor_link()
        main_page.wait_loading_page()
        main_page.add_ingredient_to_cart(1)
        main_page.add_ingredient_to_cart(3)
        main_page.make_order()
        main_page.wait_loading_page()
        main_page.wait_loading_page()
        main_page.close_modal()
        main_page.wait_closing_modal()
        main_page.click_order_feed_link()
        order_feed_page.wait_loading_page()
        assert orders_count < order_feed_page.get_today_orders()

    @allure.step("после оформления заказа его номер появляется в разделе «В работе»")
    def test_order_number_appears_in_inprogress_section(self, login, driver):
        main_page = MainPage(login)
        order_feed_page = OrderFeedPage(driver)
        main_page.wait_loading_page()
        main_page.add_ingredient_to_cart(1)
        main_page.add_ingredient_to_cart(3)
        main_page.make_order()
        main_page.wait_loading_page()
        main_page.wait_loading_page()
        order_number = '0' + main_page.get_order_number()
        main_page.close_modal()
        main_page.wait_closing_modal()
        main_page.click_order_feed_link()
        order_feed_page.wait_loading_page()
        orders = order_feed_page.get_in_progress_orders()
        assert order_number in orders
