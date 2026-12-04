import allure
from pages.base_page import BasePage
from locators.header_locators import HeaderLocators


class HeaderPage(BasePage):
    @allure.step('Кликнуть по логотипу "Самокат" в шапке')
    def click_scooter_logo(self):
        self.click_on_element(HeaderLocators.SCOOTER_LOGO)

    @allure.step('Кликнуть по логотипу "Яндекс" в шапке')
    def click_yandex_logo(self):
        self.click_on_element(HeaderLocators.YANDEX_LOGO)
