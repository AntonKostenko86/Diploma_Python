# pages/search_results_page.py
from selenium.webdriver.common.by import By
from .base_page import BasePage
from locators.search_locators import SearchLocators
from selenium.webdriver.support.ui import Select


class SearchResultsPage(BasePage):
    """Page Object для страницы результатов поиска"""

    def apply_genre_filter(self, genre_name):
        """Применяет фильтр по жанру"""
        try:
            # Открываем фильтр жанров
            self.click(SearchLocators.ADVANCED_GENRE)
            
            # Выбираем конкретный жанр
            genre_locator = (By.XPATH, f"//label[contains(text(), '{genre_name}')]")
            self.click(genre_locator)
            
            # Ждем применения фильтра
            self.find_element(SearchLocators.RESULTS_LOADED)
            self.logger.info(f"Applied genre filter: {genre_name}")
            return True

        except Exception as e:
            self.logger.error(f"Error applying genre filter: {e}")
            return False

    def apply_year_filter(self, year_from, year_to=None):
        """Применяет фильтр по году"""
        try:
            # Заполняем поле "год от"
            self.send_keys(SearchLocators.ADVANCED_YEAR_FROM, str(year_from))

            if year_to:
                # Заполняем поле "год до"
                self.send_keys(SearchLocators.ADVANCED_YEAR_TO, str(year_to))

            # Ждем применения фильтра
            self.find_element(SearchLocators.RESULTS_LOADED)
            self.logger.info(f"Applied year filter: {year_from}-{year_to if year_to else 'present'}")
            return True

        except Exception as e:
            self.logger.error(f"Error applying year filter: {e}")
            return False

    def sort_by(self, sort_option):
        """Сортирует результаты"""
        try:
            sort_dropdown = self.find_clickable_element(SearchLocators.SORT_DROPDOWN)
            select = Select(sort_dropdown)
            select.select_by_visible_text(sort_option)

            # Ждем пересортировки
            self.find_element(SearchLocators.RESULTS_LOADED)
            self.logger.info(f"Applied sorting: {sort_option}")
            return True

        except Exception as e:
            self.logger.error(f"Error sorting: {e}")
            return False

    def get_result_count(self):
        """Возвращает количество результатов"""
        try:
            # Сначала пробуем найти счетчик
            count_element = self.find_element(SearchLocators.RESULTS_COUNT, timeout=5)
            count = int(count_element.text.replace(' ', ''))
            self.logger.info(f"Found via counter: {count}")
            return count
        except Exception:
            # Если счетчик не найден, считаем элементы
            results = self.find_elements(SearchLocators.RESULT_ITEMS)
            self.logger.info(f"Found via elements: {len(results)}")
            return len(results)