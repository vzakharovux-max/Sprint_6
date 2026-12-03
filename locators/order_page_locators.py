from selenium.webdriver.common.by import By


class OrderPageLocators:
    # --- Первая форма: "Для кого самокат" ---
    NAME_INPUT = (By.XPATH, "//input[@placeholder='* Имя']")
    SURNAME_INPUT = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS_INPUT = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    METRO_INPUT = (By.XPATH, "//input[@placeholder='* Станция метро']")
    PHONE_INPUT = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")

    # Шаблон локатора станции метро в выпадающем списке
    @staticmethod
    def metro_station_option(station_name):
        return (By.XPATH, f"//div[text()='{station_name}']/parent::button")


    # --- Вторая форма: "Про аренду" ---
    DATE_INPUT = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    # Заголовок страницы, чтобы кликнуть по нему и закрыть выпадающий календарь
    RENT_HEADER = (By.XPATH, "//div[text()='Про аренду']")
    RENTAL_PERIOD_DROPDOWN = (By.XPATH, "//div[contains(@class, 'Dropdown-placeholder')]")
    COMMENT_INPUT = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")
    SUBMIT_ORDER_BUTTON = (By.XPATH, "//div[contains(@class, 'Order_Buttons')]/button[text()='Заказать']")

    # Шаблон локатора срока аренды в выпадающем списке
    @staticmethod
    def rental_period_option(period_text):
        return (By.XPATH, f"//div[contains(@class, 'Dropdown-option') and text()='{period_text}']")

    # Локатор чекбокса цвета самоката ('black' или 'grey')
    @staticmethod
    def scooter_color_checkbox(color_id):
        return (By.ID, color_id)

    # --- Модальное окно подтверждения и успеха ---
    CONFIRM_YES_BUTTON = (By.XPATH, "//button[text()='Да']")
    ORDER_SUCCESS_MODAL = (By.XPATH, "//div[contains(@class, 'Order_ModalHeader') and contains(text(), 'Заказ оформлен')]")
