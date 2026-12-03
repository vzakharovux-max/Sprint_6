from selenium.webdriver.common.by import By


class MainPageLocators:
    # Кнопка принятия кук "да все привыкли"
    COOKIE_ACCEPT_BUTTON = (By.ID, "rcc-confirm-button")

    # Верхняя кнопка "Заказать" в хедере
    HEADER_ORDER_BUTTON = (By.XPATH, "//div[contains(@class, 'Header_Nav')]/button[text()='Заказать']")
    # Нижняя кнопка "Заказать" в блоке "Как это работает"
    BOTTOM_ORDER_BUTTON = (By.XPATH, "//div[contains(@class, 'Home_FinishButton')]/button[text()='Заказать']")

    # Заголовок блока "Вопросы о важном"
    FAQ_SECTION_HEADER = (By.XPATH, "//div[text()='Вопросы о важном']")

    # Шаблон локатора вопроса в аккордеоне (подставляется индекс 0..7)
    @staticmethod
    def faq_question_locator(index):
        return (By.ID, f"accordion__heading-{index}")

    # Шаблон локатора ответа в аккордеоне (подставляется индекс 0..7)
    @staticmethod
    def faq_answer_locator(index):
        return (By.ID, f"accordion__panel-{index}")
