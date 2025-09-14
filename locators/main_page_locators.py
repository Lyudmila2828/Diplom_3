from selenium.webdriver.common.by import By


class MainPageLocators:
    CONSTRUCTOR_LINK_LOCATOR = (By.XPATH, "//a[@href='/']")
    ORDER_FEED_LINK_LOCATOR = (By.XPATH, "//a[@href='/feed']")
    LOGIN_BUTTON_LOCATOR = (By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]")
    MAKE_ORDER_BUTTON_LOCATOR = (
        By.XPATH,
        '//button[contains(text(), "Оформить заказ")]',
    )
    BASKET_LOCATOR = (By.XPATH, "//div[contains(@class, 'BurgerConstructor_basket')]")
    MODAL_LOCATOR = (By.XPATH, "//div[contains(@class, 'modal')]")
    MODAL_OVERLAY_LOCATOR = (By.XPATH, '//img[contains(@class, "Modal_modal__loading")]')
    CLOSE_MODAL_BUTTON_LOCATOR = (By.XPATH, "//button[contains(@class, 'Modal_modal__close')]")
    ORDER_NUMBER_LOCATOR = (By.XPATH, "//h2[contains(@class, 'Modal_modal__title')]")

    @staticmethod
    def get_ingredient_locator(index):
        return (
            By.XPATH,
            f'//a[contains(@class, "BurgerIngredient_ingredient")][{index}]',
        )

    @staticmethod
    def get_ingredient_counter_locator(index):
        return (
            By.XPATH,
            f"//a[contains(@class, 'BurgerIngredient_ingredient')][{index}]//p[contains(@class, 'counter')]",
        )
