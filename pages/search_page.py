# pages/advanced_search_page.py
from .base_page import BasePage
from locators.search_locators import SearchLocators
from selenium.webdriver.support.ui import Select
from time import sleep


class SearchPage(BasePage):
    """Page Object для расширенного поиска"""
    
    def __init__(self, driver):
        super().__init__(driver)
        self.url = "https://www.kinopoisk.ru/s/"

    def open(self):
        """Открывает страницу расширенного поиска"""
        self.logger.info(f"Opening advanced search page: {self.url}")
        self.driver.get(self.url)  
        self.find_element(SearchLocators.ADVANCED_SEARCH_FORM)
        return self

    def set_name(self, name):
        """Устанавливает название фильма"""
        if name:
            self.send_keys(SearchLocators.ADVANCED_NAME_FIELD, name)
        return self

    def set_year(self, year):
        """Устанавливает год выпуска"""
        dropdown = self.find_element(SearchLocators.ADVANCED_YEAR_FROM)
        Select(dropdown).select_by_value(str(year))
        sleep(1)
        return self

    def set_genre(self, genre_value):
        """Устанавливает жанр"""
        dropdown = self.find_element(SearchLocators.ADVANCED_GENRE)
        
        # Логирование доступных опций
        options = dropdown.find_elements_by_tag_name("option")
        self.logger.info("Available genres:")
        for option in options:
            self.logger.info(f"  Value: {option.get_attribute('value')}, Text: {option.text}")
        
        Select(dropdown).select_by_value(str(genre_value))
        sleep(1)
        return self

    def submit(self):
        """Выполняет поиск"""
        original_url = self.driver.current_url
        self.click(SearchLocators.ADVANCED_SUBMIT)
        self.wait_for_url_change(original_url)
        sleep(3)  # Ждем загрузки результатов
        return self

    def get_results_count(self):
        """Возвращает количество результатов"""
        results = self.find_elements(SearchLocators.RESULT_ITEMS)
        return len(results)
    
    def enter_search_query(self, query):
        """Вводит поисковый запрос"""
        self.send_keys(SearchLocators.SEARCH_INPUT, query)
        return self

    def search(self, query):
        """Выполняет поиск по запросу"""
        return self.enter_search_query(query).submit()

    def wait_for_suggestions(self):
        """Ожидает появления подсказок"""
        try:
            self.find_element(SearchLocators.SUGGEST_LIST, timeout=5)
            return True
        except Exception:
            return False