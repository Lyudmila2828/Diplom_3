import allure

from data import BASE_URL, FEED_URL
from pages.main_page import MainPage


@allure.feature("Проверка основной функциональности")
class TestBasicFunctionality:
    @allure.step("переход по клику на «Конструктор»")
    def test_click_constructor(self, login):
        main_page = MainPage(login)
        main_page.wait_loading_page()
        main_page.click_constructor_link()
        assert main_page.get_current_url() == BASE_URL

    @allure.step("переход по клику на раздел «Лента заказов»")
    def test_click_order_feed(self, login):
        main_page = MainPage(login)
        main_page.wait_loading_page()
        main_page.click_order_feed_link()
        assert main_page.get_current_url() == FEED_URL

    @allure.step("если кликнуть на ингредиент, появится всплывающее окно с деталями")
    def test_click_ingredient(self, login):
        main_page = MainPage(login)
        main_page.wait_loading_page()
        main_page.click_on_ingredient(1)
        assert main_page.is_modal_opened()

    @allure.step("всплывающее окно закрывается кликом по крестику")
    def test_close_modal(self, login):
        main_page = MainPage(login)
        main_page.wait_loading_page()
        main_page.click_on_ingredient(1)
        main_page.close_modal()
        main_page.wait_closing_modal()
        assert not main_page.is_modal_opened()

    @allure.step(
        "при добавлении ингредиента в заказ счётчик этого ингредиента увеличивается"
    )
    def test_ingredient_counter(self, login):
        main_page = MainPage(login)
        main_page.wait_loading_page()
        main_page.add_ingredient_to_cart(1)
        assert main_page.get_ingredient_counter_value(1) == 2