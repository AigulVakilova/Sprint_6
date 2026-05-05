import allure
import pytest
from data import TestData
from pages.main_page import MainPage

@allure.feature("FAQ")
@allure.story("Раздел 'Вопросы о важном'")
class TestFAQ:

    @allure.title("Проверка ответа на вопрос {index}")
    @pytest.mark.parametrize(
        "index",
        [0, 1, 2, 3, 4, 5, 6, 7],
        ids=["faq_0", "faq_1", "faq_2", "faq_3", "faq_4", "faq_5", "faq_6", "faq_7"]
    )
    def test_faq_answer(self, driver, index):
        main_page = MainPage(driver)
        main_page.open_main_page()
        main_page.close_cookie_banner()

        main_page.click_on_faq_by_index(index)
        actual_answer = main_page.get_faq_answer_by_index(index)

        assert actual_answer == TestData.EXPECTED_ANSWERS[index], \
            f"Ожидалось: {TestData.EXPECTED_ANSWERS[index]} Получено: {actual_answer}"
        