# locators/search_locators.py
from selenium.webdriver.common.by import By


class SearchLocators:
    """Локаторы для поиска"""
    
    # Базовая поисковая строка
    SEARCH_INPUT = (By.NAME, "kp_query")
    SEARCH_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    SUGGEST_LIST = (By.CSS_SELECTOR, ".suggest-container, .suggest-list, .autocomplete-list")
    
    # Результаты поиска
    SEARCH_RESULTS = [
        (By.CSS_SELECTOR, ".film"),
        (By.CSS_SELECTOR, ".movie"),
        (By.CSS_SELECTOR, "[data-testid*='film']"),
        (By.CSS_SELECTOR, "div > h3"),
        (By.CSS_SELECTOR, "a[href*='/film/']")
    ]
    
    # Расширенный поиск
    ADVANCED_SEARCH_FORM = (By.CSS_SELECTOR, "form[name='film_search']")
    ADVANCED_NAME_FIELD = (By.CSS_SELECTOR, "input[name='m_act[find]']")
    ADVANCED_YEAR_FROM = (By.CSS_SELECTOR, "select[name='m_act[from_year]']")
    ADVANCED_YEAR_TO = (By.CSS_SELECTOR, "select[name='m_act[to_year]']")
    ADVANCED_GENRE = (By.CSS_SELECTOR, "select[name='m_act[genre][]']")
    ADVANCED_SUBMIT = (By.CSS_SELECTOR, "input[type='button'][value='поиск']")
    
    # Альтернативные селекторы для кнопки поиска
    SUBMIT_BUTTON_VARIANTS = [
        "input[type='submit']",
        "input[value*='Найти']",
        "input[value*='Поиск']",
        "button[type='submit']",
        ".search-btn",
        "input[value=' найти ']",
        "input[value=' поиск ']",
    ]
    
    # Сортировка и фильтры
    SORT_DROPDOWN = (By.CSS_SELECTOR, "select[name='sort'], .sort-select")
    SORT_OPTIONS = [
        "select[name*='sort']",
        "select[name*='order']",
        ".sort-select",
        "[data-sort]",
        "[data-testid*='sort']",
    ]
    
    # Результаты
    RESULTS_COUNT = (By.CSS_SELECTOR, ".results-count, .search-result-count")
    RESULT_ITEMS = (By.CSS_SELECTOR, ".element, .film-item, .movie, .search_item")
    RESULTS_LOADED = (By.CSS_SELECTOR, ".results-loaded")