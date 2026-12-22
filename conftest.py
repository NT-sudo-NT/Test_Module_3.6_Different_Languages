# conftest.py добавляет параметр --language и создаёт Chrome с указанной локалью
# Меняется в команде: 
# py -m pytest --language=es test_items.py
# для запуска работы кода только значение language=ru,fr,en и так далее

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def pytest_addoption(parser):
    parser.addoption(
        "--language",
        action="store",
        default="en",
        help="Browser language",
    )


@pytest.fixture
def browser(request):
    user_language = request.config.getoption("--language")

    options = Options()
    options.add_experimental_option(
        "prefs",
        {"intl.accept_languages": user_language},
    )

    driver = webdriver.Chrome(options=options)
    try:
        yield driver
    finally:
        driver.quit()
