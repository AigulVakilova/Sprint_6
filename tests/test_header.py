import allure
from pages.main_page import MainPage

@allure.feature("Навигация")
@allure.story("Переходы по логотипам на главной странице")
class TestNavigation:
    @allure.title("Клик по логотипу Самоката возвращает на главную страницу")
    def test_click_on_logo_scooter_redirect_to_main_page(self, driver):
        main_page = MainPage(driver)

        main_page.open_main_page()
        main_page.close_cookie_banner()

        main_page.click_on_order_button_up()
        main_page.click_on_logo_scooter()

        assert main_page.is_main_page_opened(), \
            f"Ожидался переход на главную страницу Самоката, но текущий URL: {main_page.get_current_url()}"

    @allure.title("Клик по логотипу Яндекса открывает Дзен в новой вкладке")
    def test_click_on_logo_yandex_redirect_to_dzen(self, driver):
        main_page = MainPage(driver)

        main_page.open_main_page()
        main_page.close_cookie_banner()

        main_page.click_on_logo_yandex()
        main_page.switch_to_dzen_and_wait()
        
        assert main_page.is_dzen_opened(), \
            f"Ожидался переход на главную страницу Дзена, но текущий URL: {main_page.get_current_url()}"
