import allure
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):
    @allure.title("Клик на кнопку входа")
    def click_login_link(self):
        self.click_on_element(MainPageLocators.LOGIN_BUTTON_LOCATOR)

    @allure.title("Клик на ссылку Конструктор")
    def click_constructor_link(self):
        self.click_on_element(MainPageLocators.CONSTRUCTOR_LINK_LOCATOR)

    @allure.title("Клик на ссылку Лента Заказов")
    def click_order_feed_link(self):
        self.click_on_element(MainPageLocators.ORDER_FEED_LINK_LOCATOR)

    @allure.title("Ожидание загрузки страницы")
    def wait_loading_page(self):
        self.wait_for_element_hide(MainPageLocators.MODAL_OVERLAY_LOCATOR)

    @allure.title("Кликнуть на ингредиент")
    def click_on_ingredient(self, index):
        self.click_on_element(MainPageLocators.get_ingredient_locator(index))
        
    @allure.title("Закрыть модальное окно")
    def close_modal(self):
        self.click_on_element(MainPageLocators.CLOSE_MODAL_BUTTON_LOCATOR)
        
    @allure.step("Проверить открытие модального окна с информацией об ингредиенте")
    def is_modal_opened(self):
        return self.is_element_displayed(MainPageLocators.MODAL_LOCATOR)
    
    @allure.title("Ожидание закрытия модального окна")
    def wait_closing_modal(self):
        self.wait_for_element_hide(MainPageLocators.CLOSE_MODAL_BUTTON_LOCATOR)

    @allure.step("Добавить ингредиент в корзину")
    def add_ingredient_to_cart(self, index):
        source = self.wait_for_element(MainPageLocators.get_ingredient_locator(index))
        target = self.wait_for_element(MainPageLocators.BASKET_LOCATOR)
        self.drag_and_drop_element(source, target)
        
    @allure.step("Получить значение счетчика")
    def get_ingredient_counter_value(self, index):
        counter = self.get_text_on_element(MainPageLocators.get_ingredient_counter_locator(index))
        return int(counter) if counter else 0
    
    @allure.step("Сделать заказ")
    def make_order(self):
        self.click_on_element(MainPageLocators.MAKE_ORDER_BUTTON_LOCATOR)

    @allure.step("Получить номер заказа")
    def get_order_number(self):
        order_number = self.get_text_on_element(MainPageLocators.ORDER_NUMBER_LOCATOR)
        return order_number