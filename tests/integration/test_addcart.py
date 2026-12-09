
from selenium.webdriver.common.action_chains import ActionChains
import pytest
import allure
from src.sel import *
import time

@pytest.mark.integration
@allure.story("Параметрезированный интеграционный тест добавления товаров в корзину")
@allure.feature("Интеграция: Каталог -> Карточка товара -> Корзина")
@pytest.mark.parametrize("product_id", ["81557","81552","78063"], ids=["sink_81557", "sink_81552", "sink_78063"])

def test_add_params_sink_to_cart(login_akakiy,product_id):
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
    with allure.step(f"Наведение и добавление раковин ID {product_id} в корзину"):
        product_card=toFind(driver,By.CSS_SELECTOR, f"div.products-view-item[data-product-id='{product_id}']")
        product_name=product_card.find_element(By.CSS_SELECTOR, "img.products-view-picture").text
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", product_card)
        time.sleep(1)
        ActionChains(driver).move_to_element(product_card).perform()
        time.sleep(1)
        add_to_cart_btn=toFind(driver,By.CSS_SELECTOR,f"a.add-to-cart-product-view[data-product-id='{product_id}']")
        add_to_cart_btn.click()
        assert getScreen(driver,205)
    with allure.step("Закрытие всплывающего окна 'Товар добавлен в корзину'"):
        continue_btn=toFind(driver,By.CSS_SELECTOR, "a[data-ng-click='cartPopup.close()']")
        continue_btn.click()
        time.sleep(1)
        assert getScreen(driver,206)
    with allure.step("Переход в корзину и проверка добавленного товара"):
        toClick(driver,By.CSS_SELECTOR,"a.site-head-cart")
        cart_title=toFind(driver,By.CSS_SELECTOR, "h1.cart-title").text
        assert cart_title=="Корзина"
        assert "/cart" in driver.current_url
        assert product_name in driver.page_source
        assert getScreen(driver,207)





























