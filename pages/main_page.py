import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators
from locators.faq_locators import FAQLocators
from urls import Urls

class MainPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)
   
    @allure.step("Открыть главную страницу")
    def open_main_page(self):
        self.open_page(Urls.BASE_URL)

    @allure.step("Проверить, что главная страница открыта")
    def is_main_page_opened(self):
        return self.get_current_url() == Urls.BASE_URL
    
    @allure.step("Кликнуть на кнопку Заказать наверху страницы")
    def click_on_order_button_up(self):
        self.scroll_to_element(MainPageLocators.ORDER_BUTTON_UP)
        self.click_on_element(MainPageLocators.ORDER_BUTTON_UP)

    @allure.step("Кликнуть на кнопку Заказать внизу страницы")
    def click_on_order_button_down(self):
        self.scroll_to_element(MainPageLocators.ORDER_BUTTON_DOWN)
        self.js_click(MainPageLocators.ORDER_BUTTON_DOWN) 

    @allure.step("Кликнуть на логотип Самокат")
    def click_on_logo_scooter(self):
        self.click_on_element(MainPageLocators.SCOOTER_LOGO)

    @allure.step("Кликнуть на логотип Яндекс")
    def click_on_logo_yandex(self):
        self.click_on_element(MainPageLocators.YANDEX_LOGO)

    @allure.step("Кликнуть на вопрос из FAQ по индексу {index}")
    def click_on_faq_by_index(self, index):
        locator = FAQLocators.FAQ_QUESTIONS[index]
        if locator:
            self.scroll_to_element(locator)
            self.js_click(locator)
        else:
            raise ValueError(f"Неверный индекс вопроса: {index}. Допустимые индексы: 0-7")

    @allure.step("Получить ответ на вопрос по индексу {index}")
    def get_faq_answer_by_index(self, index):
        locator = FAQLocators.FAQ_ANSWERS[index]
        if locator:
            self.wait_for_element_visible(locator)
            return self.get_text_of_element(locator)
        else:
            raise ValueError(f"Неверный индекс ответа: {index}. Допустимые индексы: 0-7")

    @allure.step("Закрыть баннер куки")
    def close_cookie_banner(self):
        try:
            self.wait_for_element_visible(MainPageLocators.COOKIE_BUTTON)
            self.js_click(MainPageLocators.COOKIE_BUTTON)
            self.wait_for_element_to_disappear(MainPageLocators.COOKIE_BUTTON)
        except:
            pass

    @allure.step("Переключиться на вкладку Дзена и дождаться загрузки")
    def switch_to_dzen_and_wait(self):
        self.switch_to_another_tab()
        self.wait_for_url_to_contain(Urls.DZEN_URL)

    @allure.step("Проверить, что открыт Дзен")
    def is_dzen_opened(self):
        return Urls.DZEN_URL in self.get_current_url()  
