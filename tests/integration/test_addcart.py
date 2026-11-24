

import pytest
import allure
from src.sel import *
import time

@pytest.mark.integration
@allure.story("Параметрезированный интеграционный тест добавления товаров в корзину")
@allure.feature("Интеграция: Каталог -> Карточка товара -> Корзина")
@pytest.mark.parametrize("product_index", [0,1,2], ids=["First_sink", "Second_sink", "Third_sink"])

def test_add_params_sink_to_cart(login_akakiy,product_index):
    driver=login_akakiy
    with allure.step("Переход на вкладку 'Сантехника'"):
        toClick(driver,By.LINK_TEXT,"Сантехника")
        time.sleep(1)
        h1_title=toFind(driver,By.TAG_NAME, "h1")
        actual_text=h1_title.text
        assert "Каталог сантехники для ванных комнат" in actual_text
        assert "/santekhnika" in driver.current_url
        assert getScreen(driver, 202)
    with allure.step("Переход на вкладку раковины"):
        time.sleep(1)
        toClick(driver,By.CSS_SELECTOR,  "a.product-categories-header-slim-title[href*='/categories/rakoviny']")
        h1_title = toFind(driver, By.TAG_NAME, "h1")
        actual_text=h1_title.text
        assert "Раковины для комплектации санузлов от известных брендов" in actual_text
        assert "/rakoviny" in driver.current_url
        assert getScreen(driver, 203)
    with allure.step("Переход в подраздел 'Накладные раковины'"):
        toClick(driver,By.CSS_SELECTOR,  "a.product-categories-header-slim-title[href*='/categories/nakladnaya-rakovina']")
        h1_title = toFind(driver, By.TAG_NAME, "h1")
        actual_text=h1_title.text
        assert "Накладные раковины" in actual_text
        assert "/nakladnaya-rakovina" in driver.current_url
        assert getScreen(driver, 204)

















