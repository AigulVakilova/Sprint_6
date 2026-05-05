import allure
from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators

class OrderPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Выбрать станцию метро: {station_name}")
    def select_metro_station(self, station_name):
        field = self.wait_for_element_visible(OrderPageLocators.METRO_FIELD)
        field.click()
        field.clear()
        field.send_keys(station_name)

        self.wait_for_element_visible(OrderPageLocators.METRO_STATION_LIST)
        suggestions = self.driver.find_elements(*OrderPageLocators.METRO_STATION_LIST)
        for suggestion in suggestions:
            if station_name in suggestion.text:
                suggestion.click()
                break
            
    @allure.step("Выбрать срок аренды: {period_name}")
    def select_rental_period(self, period_name):
        period_locators = {
            "сутки": OrderPageLocators.RENTAL_PERIOD_ONE_DAY,
            "трое суток": OrderPageLocators.RENTAL_PERIOD_THREE_DAYS,
        }
        self.scroll_to_element(period_locators[period_name])
        self.click_on_element(period_locators[period_name])
       

    @allure.step("Выбрать цвет самоката {color_name}")
    def select_scooter_color(self, color_name):
        color_locators = {
            "black": OrderPageLocators.SCOOTER_BLACK_COLOUR,
            "grey": OrderPageLocators.SCOOTER_GREY_COLOUR,
        }
        self.click_on_element(color_locators[color_name])

    @allure.step("Заполнить первую форму: Для кого самокат")
    def fill_first_form(self, data):
        self.wait_for_element_visible(OrderPageLocators.NAME_FIELD)
        self.send_keys_to_element(OrderPageLocators.NAME_FIELD, data["name"])
        self.send_keys_to_element(OrderPageLocators.SURNAME_FIELD, data["last_name"])
        self.send_keys_to_element(OrderPageLocators.ADDRESS_FIELD, data["address"])
        self.select_metro_station(data["metro_station"])
        self.send_keys_to_element(OrderPageLocators.PHONE_FIELD, data["phone"])
        self.click_on_element(OrderPageLocators.NEXT_BUTTON)

    @allure.step("Выбрать дату доставки: {date_str}")
    def select_delivery_date(self, date_str):
        day = int(date_str.split(".")[0])

        date_field = self.wait_for_element_visible(OrderPageLocators.DATE_FIELD)
        date_field.click()

        date_day = self.wait_for_element_clickable(OrderPageLocators.date_by_day(day))
        self.scroll_to_element(OrderPageLocators.date_by_day(day))
        date_day.click()
        self.driver.execute_script("arguments[0].blur();", date_field)

    @allure.step("Заполнить вторую форму: Про аренду")
    def fill_second_form(self, data):
        self.select_delivery_date(data["delivery_date"])
        self.click_on_element(OrderPageLocators.RENTAL_PERIOD_DROPDOWN)
        self.wait_for_element_visible(OrderPageLocators.DROPDOWN_MENU, timeout=5)
        self.select_rental_period(data["rental_period"])
        self.select_scooter_color(data["scooter_color"])
        self.send_keys_to_element(OrderPageLocators.COMMENT_FIELD, data["comment"])

    @allure.step("Подтвердить заказ")
    def confirm_order(self):
        self.click_on_element(OrderPageLocators.BUTTON_ORDER)
        self.click_on_element(OrderPageLocators.BUTTON_YES)

    @allure.step("Проверить, что заказ оформлен")
    def is_order_placed(self):
        return self.is_element_visible(OrderPageLocators.ORDER_SUCCESS_MODAL)
