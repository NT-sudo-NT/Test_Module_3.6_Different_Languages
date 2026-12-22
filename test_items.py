# test_items.py проверяет наличие кнопки добавления в корзину.
# Селектор .btn-add-to-basket используется для этой кнопки на странице товара.

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import time

link = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"


def test_guest_should_see_add_to_basket_button(browser):

    browser.get(link)

    button = WebDriverWait(browser, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, ".btn-add-to-basket"))
    )

    assert button.is_displayed(), "Кнопка добавления в корзину не отображается"
    time.sleep(30)
    