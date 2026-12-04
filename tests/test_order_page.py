import allure
import pytest
from pages.main_page import MainPage
from pages.order_page import OrderPage
from data import TestData


class TestOrderPage:
    @allure.title('Позитивный сценарий заказа самоката (точка входа: {button_position})')
    @allure.description(
        'Проверка полного цикла оформления заказа через верхнюю и нижнюю кнопки "Заказать" '
        'с двумя наборами тестовых данных'
    )
    @pytest.mark.parametrize(
        'button_position, order_data',
        [
            ('header', TestData.ORDER_DATA_1),
            ('bottom', TestData.ORDER_DATA_2),
        ]
    )
    def test_successful_scooter_order(self, driver, button_position, order_data):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        main_page.accept_cookies()
        main_page.click_order_button(button_position)
        order_page.make_order(order_data)

        assert order_page.is_order_success_modal_displayed(), (
            'Всплывающее окно с сообщением об успешном создании заказа не отобразилось'
        )
