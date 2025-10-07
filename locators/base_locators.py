# locators/base_locators.py
from selenium.webdriver.common.by import By


class BaseLocators:
    """Базовые локаторы, общие для всех страниц"""
    BODY = (By.TAG_NAME, "body")
    H1 = (By.TAG_NAME, "h1")
    LOADING_INDICATOR = (By.CSS_SELECTOR, ".loading, .spinner, [data-loading]")