from selenium.webdriver.common.by import By


class AuthPageLocators:
    EMAIL_INPUT_LOCATOR = (By.XPATH, "//input[@type='text']")
    PASSWORD_INPUT_LOCATOR = (By.XPATH, "//input[@type='password']")
    LOGIN_BUTTON_LOCATOR = (By.XPATH, "//button[contains(text(), 'Войти')]")
