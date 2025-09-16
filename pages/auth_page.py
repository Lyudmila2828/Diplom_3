import allure
from locators.auth_page_locators import AuthPageLocators
from pages.base_page import BasePage


class AuthPage(BasePage):
    @allure.step("Авторизация")
    def auth(self, email, password):
        self.send_keys_to_input(AuthPageLocators.EMAIL_INPUT_LOCATOR, email)
        self.send_keys_to_input(AuthPageLocators.PASSWORD_INPUT_LOCATOR, password)
        self.click_on_element(AuthPageLocators.LOGIN_BUTTON_LOCATOR)