import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):
    @allure.step('Принять куки, если баннер отображается')
    def accept_cookies(self):
        try:
            self.click_on_element(MainPageLocators.COOKIE_ACCEPT_BUTTON, timeout=3)
        except Exception:
            pass

    @allure.step('Проскроллить до раздела "Вопросы о важном"')
    def scroll_to_faq_section(self):
        self.scroll_to_element(MainPageLocators.FAQ_SECTION_HEADER)

    @allure.step('Кликнуть на вопрос №{index} в разделе "Вопросы о важном"')
    def click_faq_question(self, index):
        question_locator = MainPageLocators.faq_question_locator(index)
        self.scroll_to_element(question_locator)
        self.click_on_element(question_locator)

    @allure.step('Получить текст ответа на вопрос №{index}')
    def get_faq_answer_text(self, index):
        answer_locator = MainPageLocators.faq_answer_locator(index)
        return self.get_text_of_element(answer_locator)

    @allure.step('Нажать верхнюю кнопку "Заказать" в хедере')
    def click_header_order_button(self):
        self.click_on_element(MainPageLocators.HEADER_ORDER_BUTTON)

    @allure.step('Нажать нижнюю кнопку "Заказать" на странице')
    def click_bottom_order_button(self):
        self.scroll_to_element(MainPageLocators.BOTTOM_ORDER_BUTTON)
        self.click_on_element(MainPageLocators.BOTTOM_ORDER_BUTTON)

    @allure.step('Нажать на кнопку "Заказать" ({button_position})')
    def click_order_button(self, button_position):
        if button_position == 'header':
            self.click_header_order_button()
        elif button_position == 'bottom':
            self.click_bottom_order_button()
