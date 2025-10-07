# pages/auth_page.py
from .base_page import BasePage
from locators.auth_locators import AuthLocators
import time


class AuthPage(BasePage):
    """Page Object для страницы авторизации"""
    
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = AuthLocators()  # ← ДОБАВИТЬ ЭТУ СТРОКУ

    def wait_for_auth_page(self):
        """Ожидает загрузки страницы авторизации"""
        time.sleep(2)  # Даем время для редиректа
        try:
            self.find_element(AuthLocators.PASSPORT_ELEMENTS, timeout=15)
            self.logger.info("Auth page loaded successfully")
            return True
        except Exception:
            self.logger.warning("Auth page not loaded as expected")
            return False

    def enter_phone(self, phone):
        """Вводит номер телефона"""
        try:
            field = self.find_element(AuthLocators.PHONE_FIELD)  # ← Использовать AuthLocators напрямую
        except Exception:
            field = self.find_element(AuthLocators.PHONE_FIELD_ALT)  # ← Использовать AuthLocators напрямую
        
        field.clear()
        field.send_keys(phone)
        self.logger.info(f"Phone number entered: {phone}")

    def click_more_options(self):
        """Кликает 'Ещё' для дополнительных опций"""
        self.click(AuthLocators.MORE_OPTIONS_BUTTON)  # ← Использовать AuthLocators напрямую
        time.sleep(1)  # Ждем анимации

    def select_email_option(self):
        """Выбирает вход по почте"""
        self.click(AuthLocators.EMAIL_OPTION)  # ← Использовать AuthLocators напрямую

    def select_username_option(self):
        """Выбирает вход по логину из popup"""
        buttons = self.find_elements(AuthLocators.LOGIN_BY_USERNAME_OPTION)  # ← Использовать AuthLocators напрямую
        for button in buttons:
            if "логину" in button.text.lower() or "войти" in button.text.lower():
                button.click()
                self.logger.info("Username login option selected")
                return
        # Если не нашли по тексту, кликаем последнюю кнопку
        if buttons:
            buttons[-1].click()

    def enter_email(self, email):
        """Вводит email/логин"""
        self.send_keys(AuthLocators.EMAIL_FIELD, email)  # ← Использовать AuthLocators напрямую

    def enter_password(self, password):
        """Вводит пароль"""
        self.send_keys(AuthLocators.PASSWORD_FIELD, password)  # ← Использовать AuthLocators напрямую

    def submit(self):
        """Отправляет форму"""
        self.click(AuthLocators.SUBMIT_BUTTON)  # ← Использовать AuthLocators напрямую

    def login_via_email(self, email, password):
        """Полный процесс входа через email"""
        self.click_more_options()
        self.select_email_option()
        self.enter_email(email)
        self.submit()
        self.enter_password(password)
        self.submit()
        return self