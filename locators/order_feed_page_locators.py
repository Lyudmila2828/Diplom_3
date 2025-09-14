from selenium.webdriver.common.by import By

class OrderFeedPageLocators:
    TOTAL_COMPLETED_ORDERS_LOCATOR = (By.XPATH, '//p[text()="Выполнено за все время:"]/following-sibling::p')
    TODAY_COMPLETED_ORDERS_LOCATOR = (By.XPATH, '//p[text()="Выполнено за сегодня:"]/following-sibling::p')
    IN_PROGRESS_ORDERS_LOCATOR = (By.XPATH, '//ul[contains(@class, "OrderFeed_orderListReady")]/li')
    LOADING_SCREEN_LOCATOR = (By.XPATH, "//div[contains(@class, 'Modal_modal__loading')]")
