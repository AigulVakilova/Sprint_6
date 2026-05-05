from selenium.webdriver.common.by import By

class MainPageLocators:
    YANDEX_LOGO = (By.XPATH, ".//a[contains(@class,'Header_LogoYandex') and @href='//ya.ru']")
    SCOOTER_LOGO = (By.XPATH, ".//a[contains(@class,'Header_LogoScooter') and @href='/']")
    COOKIE_BUTTON = (By.XPATH, ".//button[contains(@class,'App_CookieButton') and text()='да все привыкли']")
    ORDER_BUTTON_UP = (By.XPATH, "//div[contains(@class,'Header_Nav')]//button[text()='Заказать']")
    ORDER_BUTTON_DOWN = (By.XPATH, ".//div[contains(@class,'Home_FinishButton')]//button[text()='Заказать']")
