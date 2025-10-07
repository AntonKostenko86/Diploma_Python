# pages/__init__.py
from .base_page import BasePage
from .main_page import MainPage
from .auth_page import AuthPage
from .search_page import SearchPage
from .search_page import SearchPage
from .film_page import FilmPage
from .search_results_page import SearchResultsPage

__all__ = [
    'BasePage',
    'MainPage', 
    'AuthPage',
    'SearchPage',
    'SearchPage', 
    'FilmPage',
    'SearchResultsPage'
]