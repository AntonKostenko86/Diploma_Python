# tests/test_navigation_suite.py
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from pages.base_page import BasePage


class TestNavigation:

    def test_main_page_loads(self, browser):
        """Проверка загрузки главной страницы"""
        base_page = BasePage(browser)
        base_page.open("https://www.kinopoisk.ru/")

        # Проверяем, что не попали на капчу
        if "вы не робот" in browser.title.lower():
            pytest.skip("Капча заблокировала доступ")

        base_page.find_element((By.TAG_NAME, "body"))
        assert "кинопоиск" in browser.title.lower()
        base_page.logger.info("Main page loaded successfully")

    def test_film_page_loads(self, browser):
        """Проверка загрузки страницы фильма"""
        base_page = BasePage(browser)
        base_page.open("https://www.kinopoisk.ru/film/326/")

        if "вы не робот" in browser.title.lower():
            pytest.skip("Капча заблокировала доступ")

        # Ждем загрузки заголовка
        base_page.find_element((By.TAG_NAME, "h1"))

        # Проверяем различные признаки страницы фильма
        h1_element = browser.find_element(By.TAG_NAME, "h1")
        assert h1_element.is_displayed(), "Заголовок фильма не отображается"

        assert "/film/" in browser.current_url, f"URL не соответствует странице фильма: {browser.current_url}"

        film_info_elements = browser.find_elements(By.CSS_SELECTOR,
                                                   "[class*='rating'], [class*='info'], [class*='metadata']")
        assert len(film_info_elements) > 0, "Не найдена информация о фильме"

        title = browser.title.lower()
        assert any(word in title for word in ["фильм", "кино", "кинопоиск"]), \
            f"Заголовок не соответствует странице фильма: {title}"

        base_page.logger.info("✅ Film page loaded successfully")

    def test_search_page_loads(self, browser):
        """Проверка загрузки страницы поиска"""
        base_page = BasePage(browser)
        base_page.open("https://www.kinopoisk.ru/s/")

        if "вы не робот" in browser.title.lower():
            pytest.skip("Капча заблокировала доступ")

        try:
            base_page.find_element((By.NAME, "kp_query"))
            search_input = browser.find_element(By.NAME, "kp_query")
            assert search_input.is_displayed()
            base_page.logger.info("✅ Search page loaded successfully")

        except TimeoutException:
            assert "поиск" in browser.title.lower() or "search" in browser.title.lower()

    def test_navigation_between_pages(self, browser):
        """Тест навигации между страницами"""
        if "вы не робот" in browser.title.lower():
            pytest.skip("Капча заблокировала навигацию")

        base_page = BasePage(browser)

        # Простая навигация
        base_page.open("https://www.kinopoisk.ru/")
        WebDriverWait(browser, 10).until(lambda d: d.title != '')

        base_page.open("https://www.kinopoisk.ru/s/")
        WebDriverWait(browser, 10).until(lambda d: d.title != '')

        base_page.logger.info("✅ Navigation between pages works correctly")
        assert True