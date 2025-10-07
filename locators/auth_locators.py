# locators/auth_locators.py
from selenium.webdriver.common.by import By


class AuthLocators:
    """Локаторы для авторизации"""
    
    # Главная страница - кнопки входа
    LOGIN_BUTTONS = [
        (By.XPATH, "//button[contains(., 'Войти')]"),
        (By.XPATH, "//a[contains(., 'Войти')]"),
        (By.XPATH, "//*[contains(text(), 'Вход')]"),
        (By.CSS_SELECTOR, "[data-tid='login-button']"),
        (By.CSS_SELECTOR, ".header-login-button"),
        (By.XPATH, "//*[@href*='auth']"),
    ]

    # Страница Яндекс.Паспорта
    PASSPORT_ELEMENTS = (By.XPATH, "//*[contains(@id, 'passp')]")
    PHONE_FIELD = (By.ID, "passp-field-phone")
    PHONE_FIELD_ALT = (By.CLASS_NAME, "Textinput-Control_phone")
    MORE_OPTIONS_BUTTON = (By.ID, "passp:exp-register")
    EMAIL_OPTION = (By.XPATH, "//*[contains(text(), 'Почта')]")
    LOGIN_BY_USERNAME_OPTION = (By.CLASS_NAME, "RegistrationButtonPopup-itemButton")
    EMAIL_FIELD = (By.ID, "passp-field-login")
    PASSWORD_FIELD = (By.ID, "passp-field-passwd")
    SUBMIT_BUTTON = (By.ID, "passp:sign-in")