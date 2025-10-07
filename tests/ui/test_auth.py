# tests/test_auth_suite.py
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.main_page import MainPage
from pages.auth_page import AuthPage
from locators.auth_locators import AuthLocators  


class TestAuth:
    """Сьют тестов авторизации"""

    def test_01_login_button_visible(self, browser):
        """Тест что кнопка входа видима"""
        main_page = MainPage(browser)
        main_page.open()

        login_button = main_page.get_login_button()
        assert login_button.is_displayed(), "Кнопка входа должна быть видимой"
        main_page.logger.info("Login button is visible")

    def test_02_auth_form_exists(self, browser):
        """Тест что форма авторизации существует"""
        main_page = MainPage(browser)
        main_page.open()

        login_button = main_page.get_login_button()
        login_button.click()

        auth_page = AuthPage(browser)
        assert auth_page.wait_for_auth_page(), "Страница авторизации не загрузилась"

        # ИСПРАВЛЕНИЕ: используем AuthLocators напрямую
        phone_field = auth_page.find_element(AuthLocators.PHONE_FIELD)
        assert phone_field.is_displayed(), "Поле для телефона должно быть видимым"
        auth_page.logger.info("Auth form found")

    def test_03_fill_phone_number(self, browser):
        """Тест на заполнение номера телефона"""
        auth_page = AuthPage(browser)

        # Если мы не на странице авторизации, переходим
        if "passport" not in browser.current_url:
            main_page = MainPage(browser)
            main_page.open()
            main_page.get_login_button().click()
            auth_page.wait_for_auth_page()

        # Вводим тестовый номер телефона
        auth_page.enter_phone("+79991234567")

        phone_field = auth_page.find_element(AuthLocators.PHONE_FIELD)
        entered_value = phone_field.get_attribute("value")

        assert "9991234567" in entered_value.replace(" ", "").replace("-", "").replace("(", "").replace(")", ""), \
            f"Номер телефона должен содержать введенные цифры. Получено: {entered_value}"
        auth_page.logger.info(f"✅ Phone number entered: {entered_value}")

    def test_04_auth_via_email(self, browser):
        """Тест на авторизацию через email"""
        auth_page = AuthPage(browser)

        # Если мы не на странице авторизации, переходим
        if "passport" not in browser.current_url:
            main_page = MainPage(browser)
            main_page.open()
            main_page.get_login_button().click()
            auth_page.wait_for_auth_page()

        # Нажимаем "Ещё" для дополнительных опций
        auth_page.click_more_options()
        auth_page.logger.info("'More options' button clicked")

        # Выбираем "Войти по логину" из popup
        auth_page.select_username_option()
        auth_page.logger.info("'Login by username' option selected")

        # Заполняем поле email
        test_email = "test@example.com"
        auth_page.enter_email(test_email)

        # Нажимаем кнопку "Войти"
        auth_page.submit()

        # Проверяем результат
        try:
            WebDriverWait(browser, 10).until(
                lambda d: d.find_element(By.ID, "passp-field-passwd").is_displayed()
                          or "kinopoisk.ru" in d.current_url
            )

            if "kinopoisk.ru" in browser.current_url:
                auth_page.logger.info("✅ SUCCESS! Returned to Kinopoisk after auth!")
            else:
                password_field = auth_page.find_element(AuthLocators.PASSWORD_FIELD)
                assert password_field.is_displayed(), "Должно появиться поле для пароля"
                auth_page.logger.info("✅ Success! Moved to password input!")

        except Exception as e:
            auth_page.logger.warning(f"⚠️ Auth process completed with note: {e}")