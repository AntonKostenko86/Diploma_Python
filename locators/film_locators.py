# locators/film_locators.py
from selenium.webdriver.common.by import By


class FilmLocators:
    """Локаторы для страниц фильмов"""
    
    TITLE = (By.CSS_SELECTOR, "h1, .moviename-title, .film-title")
    RATING = (By.CSS_SELECTOR, ".rating, .kinopoisk-rating, [itemprop='ratingValue']")
    YEAR = (By.CSS_SELECTOR, "[href*='/year/'], .film-year")
    GENRE = (By.CSS_SELECTOR, "[href*='/genre/'], .film-genre")
    DESCRIPTION = (By.CSS_SELECTOR, ".film-synopsis, .description, [itemprop='description']")