import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

@pytest.fixture
def driver():
    # Настраиваем опции Chrome
    chrome_options = Options()
    chrome_options.add_argument("--incognito")

    # Инициализируем драйвер
    browser = webdriver.Chrome(options=chrome_options)
    browser.maximize_window()

    # Передаем драйвер в тест
    yield browser

    # Закрываем браузер после завершения теста
    browser.quit()
