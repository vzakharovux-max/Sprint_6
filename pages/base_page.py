import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step('Найти элемент с ожиданием видимости')
    def find_element_with_wait(self, locator, timeout=20):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step('Кликнуть по элементу с ожиданием кликабельности')
    def click_on_element(self, locator, timeout=20):
        element = WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )
        element.click()

    @allure.step('Ввести текст в поле')
    def send_keys_to_input(self, locator, text, timeout=20):
        element = self.find_element_with_wait(locator, timeout)
        element.clear()
        element.send_keys(text)

    @allure.step('Проскроллить страницу до элемента')
    def scroll_to_element(self, locator, timeout=20):
        element = WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step('Получить текст элемента')
    def get_text_of_element(self, locator, timeout=20):
        element = self.find_element_with_wait(locator, timeout)
        return element.text

    @allure.step('Переключиться на новую вкладку браузера')
    def switch_to_new_window(self, timeout=20):
        WebDriverWait(self.driver, timeout).until(
            lambda d: len(d.window_handles) > 1
        )
        self.driver.switch_to.window(self.driver.window_handles[-1])

    @allure.step('Ожидать, пока URL будет содержать "{expected_url_part}"')
    def wait_for_url_contains(self, expected_url_part, timeout=20):
        WebDriverWait(self.driver, timeout).until(
            EC.url_contains(expected_url_part)
        )

    @allure.step('Получить текущий URL страницы')
    def get_current_url(self):
        return self.driver.current_url
