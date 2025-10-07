# pages/film_page.py
from .base_page import BasePage
from locators.film_locators import FilmLocators


class FilmPage(BasePage):
    """Page Object для страницы фильма"""

    def get_film_title(self):
        """Получает название фильма"""
        try:
            title = self.find_element(FilmLocators.TITLE)
            return title.text
        except Exception as e:
            self.logger.error(f"Error getting film title: {e}")
            return "Название не найдено"

    def get_film_rating(self):
        """Получает рейтинг фильма"""
        try:
            rating = self.find_element(FilmLocators.RATING)
            return rating.text
        except Exception as e:
            self.logger.error(f"Error getting film rating: {e}")
            return "Рейтинг не найден"

    def get_film_year(self):
        """Получает год выпуска фильма"""
        try:
            year_element = self.find_element(FilmLocators.YEAR, timeout=5)
            return year_element.text
        except Exception:
            return "Год не найден"

    def get_film_genres(self):
        """Получает жанры фильма"""
        try:
            genre_elements = self.find_elements(FilmLocators.GENRE, timeout=5)
            return [genre.text for genre in genre_elements]
        except Exception:
            return []

    def get_film_description(self):
        """Получает описание фильма"""
        try:
            description = self.find_element(FilmLocators.DESCRIPTION, timeout=5)
            return description.text
        except Exception:
            return "Описание не найдено"

    def is_film_page_loaded(self):
        """Проверяет, что страница фильма загрузилась"""
        current_url = self.driver.current_url
        self.logger.info(f"Checking film page: {current_url}")

        # Проверяем различные признаки страницы фильма
        film_indicators = [
            "/film/",
            "movie",
            "фильм",
            "кинопоиск.ru/film"
        ]

        page_text = self.driver.page_source.lower()
        is_film_page = any(indicator in current_url.lower() for indicator in film_indicators)

        if not is_film_page:
            content_indicators = [
                "рейтинг",
                "год выпуска",
                "продолжительность",
                "смотреть онлайн",
                "актеры",
                "режиссер"
            ]
            is_film_page = any(indicator in page_text for indicator in content_indicators)

        self.logger.info(f"Is film page: {is_film_page}")
        return is_film_page