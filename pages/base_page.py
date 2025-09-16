import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from seletools.actions import drag_and_drop
from data import GLOBAL_TIMEOUT, BASE_URL


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step("Получить url страницы")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Открыть страницу")
    def open(self):
        self.driver.get(f"{BASE_URL}")

    @allure.step("Подождать видимости элемента")
    def wait_for_element(self, locator):
        return WebDriverWait(self.driver, GLOBAL_TIMEOUT).until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step("Проверить отображение элемента")
    def is_element_displayed(self, locator):
        return self.driver.find_element(*locator).is_displayed()

    @allure.step("Кликнуть на элемент")
    def click_on_element(self, locator):
        element = self.wait_for_element(locator)
        element.click()

    @allure.step("Ввести текст в поле ввода")
    def send_keys_to_input(self, locator, keys):
        element = self.wait_for_element(locator)
        element.clear()
        element.send_keys(keys)

    @allure.step("Получить текст элемента")
    def get_text_on_element(self, locator):
        element = self.wait_for_element(locator)
        return element.text

    @allure.step("Подождать изменения текста в элементе")
    def wait_for_change_text(self, locator, text):
        return WebDriverWait(self.driver, GLOBAL_TIMEOUT).until_not(
            EC.text_to_be_present_in_element(locator, text)
        )

    @allure.step("Подождать пока элемент не станет невидимым")
    def wait_for_element_hide(self, locator):
        WebDriverWait(self.driver, timeout=GLOBAL_TIMEOUT).until(
            EC.invisibility_of_element_located(locator)
        )
        return self.driver.find_element(*locator)

    @allure.step("Перетащить элемент в корзину")
    def drag_and_drop_element(self, source, target):
        drag_and_drop(self.driver, source, target)

    @allure.step("Найти элементы")
    def find_elements(self, locator):
        return self.driver.find_elements(*locator)
