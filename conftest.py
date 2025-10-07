import logging
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service 
from webdriver_manager.chrome import ChromeDriverManager
from api.search_page import Search
from api.values_api import base_url

@pytest.fixture
def driver():
    browser = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()))
    browser.maximize_window()
    yield browser
    browser.quit()

@pytest.fixture
def api():
    return Search(base_url)

@pytest.fixture
def auth_page(driver):
    from pages.auth_page import AuthPage
    return AuthPage(driver)

@pytest.fixture
def search_page(driver):
    from pages.search_page import SearchPage
    return SearchPage(driver)

def setup_logging():
    """Настройка логирования"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )


@pytest.fixture(scope="session")
def browser():
    """Фикстура браузера"""
    setup_logging()
    logger = logging.getLogger(__name__)
    
    logger.info("Starting browser session")
    chrome_options = Options()
    # Базовые настройки
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--disable-infobars")
    chrome_options.add_argument("--disable-extensions")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    # Специальные настройки для обхода детекции
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)
    chrome_options.add_argument(
        "--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.110 Safari/537.36")

    # Используем WebDriver Manager
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)

    # Убираем признаки автоматизации
    driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    driver.execute_cdp_cmd('Page.addScriptToEvaluateOnNewDocument', {
        'source': '''
            delete window.cdc_adoQpoasnfa76pfcZLmcfl_Array;
            delete window.cdc_adoQpoasnfa76pfcZLmcfl_Promise;
            delete window.cdc_adoQpoasnfa76pfcZLmcfl_Symbol;
        '''
    })
    
    yield driver
    
    logger.info("Closing browser session")
    driver.quit()


@pytest.fixture(autouse=True)
def reset_state(browser):
    """Сброс состояния между тестами"""
    browser.delete_all_cookies()
    import time
    time.sleep(2)
    yield
