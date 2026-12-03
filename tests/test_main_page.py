import allure
import pytest
from pages.main_page import MainPage
from data import TestData


class TestMainPageFaq:
    @allure.title('Проверка выпадающего списка в разделе "Вопросы о важном" (вопрос №{index})')
    @allure.description('При клике на стрелочку вопроса в разделе FAQ открывается соответствующий текст ответа')
    @pytest.mark.parametrize('index, expected_answer', TestData.FAQ_ANSWERS.items())
    def test_faq_accordion_item_opens_correct_answer(self, driver, index, expected_answer):
        main_page = MainPage(driver)
        main_page.accept_cookies()
        main_page.click_faq_question(index)
        actual_answer = main_page.get_faq_answer_text(index)

        assert actual_answer == expected_answer, (
            f'Для вопроса №{index} ожидался текст "{expected_answer}", но получен "{actual_answer}"'
        )
