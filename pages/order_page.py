import allure
from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators


class OrderPage(BasePage):
    @allure.step('Заполнить первую форму заказа ("Для кого самокат")')
    def fill_personal_info(self, order_data):
        self.send_keys_to_input(OrderPageLocators.NAME_INPUT, order_data['name'])
        self.send_keys_to_input(OrderPageLocators.SURNAME_INPUT, order_data['surname'])
        self.send_keys_to_input(OrderPageLocators.ADDRESS_INPUT, order_data['address'])

        self.click_on_element(OrderPageLocators.METRO_INPUT)
        self.send_keys_to_input(OrderPageLocators.METRO_INPUT, order_data['metro'])
        station_locator = OrderPageLocators.metro_station_option(order_data['metro'])
        self.click_on_element(station_locator)

        self.send_keys_to_input(OrderPageLocators.PHONE_INPUT, order_data['phone'])
        self.click_on_element(OrderPageLocators.NEXT_BUTTON)

    @allure.step('Заполнить вторую форму заказа ("Про аренду")')
    def fill_rent_info(self, order_data):
        self.send_keys_to_input(OrderPageLocators.DATE_INPUT, order_data['date'])
        # Кликаем по заголовку формы, чтобы закрыть выпадающий календарь
        self.click_on_element(OrderPageLocators.RENT_HEADER)

        self.click_on_element(OrderPageLocators.RENTAL_PERIOD_DROPDOWN)
        period_locator = OrderPageLocators.rental_period_option(order_data['period'])
        self.click_on_element(period_locator)

        color_locator = OrderPageLocators.scooter_color_checkbox(order_data['color'])
        self.click_on_element(color_locator)

        self.send_keys_to_input(OrderPageLocators.COMMENT_INPUT, order_data['comment'])
        self.click_on_element(OrderPageLocators.SUBMIT_ORDER_BUTTON)

    @allure.step('Подтвердить оформление заказа в модальном окне')
    def confirm_order(self):
        self.click_on_element(OrderPageLocators.CONFIRM_YES_BUTTON)

    @allure.step('Проверить отображение окна об успешном создании заказа')
    def is_order_success_modal_displayed(self):
        modal = self.find_element_with_wait(OrderPageLocators.ORDER_SUCCESS_MODAL)
        return modal.is_displayed()

    @allure.step('Пройти полный процесс заполнения и подтверждения заказа')
    def make_order(self, order_data):
        self.fill_personal_info(order_data)
        self.fill_rent_info(order_data)
        self.confirm_order()
