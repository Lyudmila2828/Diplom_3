import allure
from locators.order_feed_page_locators import OrderFeedPageLocators
from pages.base_page import BasePage


class OrderFeedPage(BasePage):

    @allure.step("Подождать окончание загрузки страницы")
    def wait_loading_page(self):
        self.wait_for_element(OrderFeedPageLocators.IN_PROGRESS_ORDERS_LOCATOR)

    @allure.step("Получить значение счетчика за все время")
    def get_total_orders(self):
        return int(
            self.get_text_on_element(
                OrderFeedPageLocators.TOTAL_COMPLETED_ORDERS_LOCATOR
            )
        )

    @allure.step("Получить значение счетчика за сегодня")
    def get_today_orders(self):
        return int(
            self.get_text_on_element(
                OrderFeedPageLocators.TODAY_COMPLETED_ORDERS_LOCATOR
            )
        )

    @allure.step("Получить список заказов в работе")
    def get_in_progress_orders(self):
        self.wait_for_change_text(
            OrderFeedPageLocators.IN_PROGRESS_ORDERS_LOCATOR,
            "Все текущие заказы готовы!",
        )
        elements = self.driver.find_elements(
            *(OrderFeedPageLocators.IN_PROGRESS_ORDERS_LOCATOR)
        )
        return [element.text for element in elements]
