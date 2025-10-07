# pages/main_page.py
from .base_page import BasePage
from locators.auth_locators import AuthLocators


class MainPage(BasePage):
    """Page Object для главной страницы Кинопоиска"""
    
    def __init__(self, driver):
        super().__init__(driver)
        self.url = "https://www.kinopoisk.ru/"

    def open(self):
        """Открывает главную страницу"""
        self.logger.info(f"Opening main page: {self.url}")
        self.driver.get(self.url)
        return self

    def get_login_button(self):
        """Находит кнопку входа"""
        return self.wait_for_any_element(AuthLocators.LOGIN_BUTTONS)

    def click_login(self):
        """Кликает на кнопку входа"""
        login_button = self.get_login_button()
        login_button.click()
        self.logger.info("Login button clicked")
        return self