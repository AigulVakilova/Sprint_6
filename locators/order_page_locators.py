from selenium.webdriver.common.by import By

class OrderPageLocators:
    # Форма 1: Для кого самокат
    NAME_FIELD = (By.XPATH, ".//input[contains(@placeholder,'Имя')]")
    SURNAME_FIELD = (By.XPATH, ".//input[contains(@placeholder,'Фамилия')]")
    ADDRESS_FIELD = (By.XPATH, ".//input[contains(@placeholder,'Адрес')]")
    METRO_FIELD = (By.XPATH, ".//input[contains(@placeholder,'Станция метро')]")
    METRO_STATION_LIST = (By.XPATH, "//div[@class='select-search__select']//li")
    DROPDOWN_MENU = (By.CSS_SELECTOR, ".Dropdown-menu")
    PHONE_FIELD = (By.XPATH, ".//input[contains(@placeholder,'Телефон: на него позвонит курьер')]")
    NEXT_BUTTON = (By.XPATH, ".//button[text()='Далее']")
    
    # Форма 2: Про аренду
    DATE_FIELD  = (By.XPATH, ".//input[contains(@placeholder,'Когда привезти самокат')]")
    RENTAL_PERIOD_DROPDOWN = (By.XPATH, "//div[text()='* Срок аренды']")
    RENTAL_PERIOD_ONE_DAY     = (By.XPATH, "//div[contains(@class,'Dropdown-option') and text()='сутки']")
    RENTAL_PERIOD_THREE_DAYS  = (By.XPATH, "//div[contains(@class,'Dropdown-option') and text()='трое суток']")
    SCOOTER_BLACK_COLOUR = (By.ID, "black")
    SCOOTER_GREY_COLOUR = (By.ID, "grey")
    COMMENT_FIELD = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")
    BUTTON_ORDER = (By.XPATH, "//div[contains(@class,'Order_Buttons')]/button[text()='Заказать']")
    BUTTON_YES = (By.XPATH, "//button[text()='Да']")
    ORDER_SUCCESS_MODAL = (By.XPATH, ".//div[contains(@class,'Order_ModalHeader')]")
    
    @staticmethod
    # Возвращает локатор для выбора конкретного дня в календаре
    def date_by_day(day):
        return (By.XPATH, f"//div[contains(@class,'react-datepicker__day') and contains(@class,'react-datepicker__day--{day:03d}')]")