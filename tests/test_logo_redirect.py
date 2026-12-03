import allure
from pages.main_page import MainPage
from pages.header_page import HeaderPage
from urls import Urls


class TestLogoRedirect:
    @allure.title('Переход на главную страницу при клике на логотип "Самокат"')
    @allure.description('При клике на логотип "Самокат" со страницы заказа происходит переход на главную страницу')
    def test_click_scooter_logo_redirects_to_main_page(self, driver):
        main_page = MainPage(driver)
        header_page = HeaderPage(driver)

        main_page.accept_cookies()
        # Переходим на страницу заказа, чтобы проверить возврат на главную
        main_page.click_header_order_button()
        header_page.click_scooter_logo()

        assert header_page.get_current_url() == Urls.MAIN_PAGE, (
            f'Ожидался переход на {Urls.MAIN_PAGE}, но текущий URL: {header_page.get_current_url()}'
        )

    @allure.title('Переход на страницу Дзена при клике на логотип "Яндекс"')
    @allure.description('При клике на логотип "Яндекс" открывается новая вкладка и через редирект загружается Дзен')
    def test_click_yandex_logo_redirects_to_dzen_in_new_window(self, driver):
        main_page = MainPage(driver)
        header_page = HeaderPage(driver)

        main_page.accept_cookies()
        header_page.click_yandex_logo()
        header_page.switch_to_new_window()
        header_page.wait_for_url_contains('dzen.ru')

        assert 'dzen.ru' in header_page.get_current_url(), (
            f'Ожидался редирект на Дзен (dzen.ru), но открылся URL: {header_page.get_current_url()}'
        )
