# utils/wait_utils.py
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time


class WaitUtils:
    """Утилиты для ожиданий"""
    
    @staticmethod
    def wait_for_page_load(driver, timeout=15):
        """Ожидает полной загрузки страницы"""
        WebDriverWait(driver, timeout).until(
            lambda d: d.execute_script("return document.readyState") == "complete"
        )

    @staticmethod
    def wait_for_any_element(driver, locators, timeout=10):
        """Ожидает появления любого из элементов"""
        wait = WebDriverWait(driver, timeout)
        for locator in locators:
            try:
                element = wait.until(EC.presence_of_element_located(locator))
                return element
            except TimeoutException:
                continue
        raise TimeoutException(f"None of the elements appeared within {timeout} seconds")

    @staticmethod
    def retry_on_stale_element(func, max_attempts=3):
        """Повторяет операцию при StaleElementReferenceException"""
        def wrapper(*args, **kwargs):
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if "stale" in str(e).lower() and attempt < max_attempts - 1:
                        time.sleep(1)
                        continue
                    raise
        return wrapper