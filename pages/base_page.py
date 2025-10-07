# pages/base_page.py
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time
import logging


class BasePage:
    """Базовый класс для всех Page Objects"""
    
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.timeout = timeout
        self.logger = logging.getLogger(__name__)
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url):
        """Открывает указанный URL"""
        self.logger.info(f"Opening URL: {url}")
        self.driver.get(url)
        return self

    def find_element(self, locator, timeout=None):
        """Находит элемент с ожиданием"""
        wait = WebDriverWait(self.driver, timeout or self.timeout)
        return wait.until(EC.presence_of_element_located(locator))

    def find_clickable_element(self, locator, timeout=None):
        """Находит кликабельный элемент"""
        wait = WebDriverWait(self.driver, timeout or self.timeout)
        return wait.until(EC.element_to_be_clickable(locator))

    def find_elements(self, locator, timeout=None):
        """Находит все элементы по локатору"""
        wait = WebDriverWait(self.driver, timeout or self.timeout)
        return wait.until(EC.presence_of_all_elements_located(locator))

    def wait_for_any_element(self, locators, timeout=None):
        """Ожидает появления любого из элементов"""
        wait = WebDriverWait(self.driver, timeout or self.timeout)
        for locator in locators:
            try:
                element = wait.until(EC.presence_of_element_located(locator))
                self.logger.info(f"Found element with locator: {locator}")
                return element
            except TimeoutException:
                continue
        raise TimeoutException(f"None of the elements appeared within {timeout or self.timeout} seconds")

    def click(self, locator, timeout=None):
        """Кликает по элементу"""
        element = self.find_clickable_element(locator, timeout)
        element.click()
        self.logger.info(f"Clicked on element: {locator}")

    def send_keys(self, locator, text, timeout=None):
        """Вводит текст в поле"""
        element = self.find_element(locator, timeout)
        element.clear()
        element.send_keys(text)
        self.logger.info(f"Entered text '{text}' in element: {locator}")

    def wait_for_url_change(self, original_url, timeout=None):
        """Ожидает изменения URL"""
        wait = WebDriverWait(self.driver, timeout or self.timeout)
        return wait.until(EC.url_changes(original_url))

    def wait_for_element_to_disappear(self, locator, timeout=None):
        """Ожидает исчезновения элемента"""
        wait = WebDriverWait(self.driver, timeout or self.timeout)
        return wait.until(EC.invisibility_of_element_located(locator))

    def take_screenshot(self, filename):
        """Сохраняет скриншот"""
        self.driver.save_screenshot(filename)
        self.logger.info(f"Screenshot saved: {filename}")

    def save_page_source(self, filename):
        """Сохраняет исходный код страницы"""
        with open(filename, "w", encoding="utf-8") as f:
            f.write(self.driver.page_source)
        self.logger.info(f"Page source saved: {filename}")