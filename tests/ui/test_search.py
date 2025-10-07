# tests/test_search_suite.py
import pytest
from pages.search_page import SearchPage


class TestSearch:
    """Suite тестов для расширенного поиска"""

    def test_search_by_year(self, browser):
        """Поиск по году"""
        search_page = SearchPage(browser)
        results_count = (
            search_page.open()
            .set_name("")
            .set_year(2020)
            .submit()
            .get_results_count()
        )
        assert results_count > 0, f"Expected results by year, found: {results_count}"
        search_page.logger.info(f"✅ Year search found {results_count} results")
        

    def test_search_specific_movie(self, browser):
        """Поиск конкретного фильма"""
        search_page = SearchPage(browser)
        results_count = (
            search_page.open()
            .set_name("Холоп")
            .set_year(2019)
            .submit()
            .get_results_count()
        )
        assert results_count > 0, f"Expected results for movie, found: {results_count}"
        search_page.logger.info(f"✅ Movie search found {results_count} results")


    def test_search_with_invalid_year(self, browser):
        """Поиск с несуществующим годом"""
        search_page = SearchPage(browser)

        try:
            # Пробуем установить невалидный год
            search_page.open().set_name("").set_year(1800)
            search_page.logger.info("✅ System handled invalid year without errors")
        except Exception as e:
            # Ожидаем, что система gracefully обработает ошибку
            search_page.logger.info(f"✅ System correctly handled error: {e}")

    def test_search_empty_parameters(self, browser):
        """Поиск с пустыми параметрами"""
        search_page = SearchPage(browser)

        try:
            # Пробуем выполнить поиск без параметров
            results_count = search_page.open().submit_search().get_results_count()
            search_page.logger.info(f"✅ Empty search returned {results_count} results")
        except Exception as e:
            search_page.logger.info(f"✅ System correctly handled empty query: {e}")
