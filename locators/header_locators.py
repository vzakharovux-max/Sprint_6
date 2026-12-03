from selenium.webdriver.common.by import By


class HeaderLocators:
    # Логотип "Самокат"
    SCOOTER_LOGO = (By.XPATH, "//a[contains(@class, 'Header_LogoScooter')]")
    # Логотип "Яндекс"
    YANDEX_LOGO = (By.XPATH, "//a[contains(@class, 'Header_LogoYandex')]")
