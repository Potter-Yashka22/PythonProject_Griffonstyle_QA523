


import time
import allure
from pages.base_page import *


class PromoSalePage(BasePage):
    MANUFACTURER_FILTER_HEADER = (
        By.XPATH,
        "//div[contains(@class, 'catalog-filter-block-header')][.//span[text()='Производитель']]",
    )
    APPLY_FILTER_BTN = (By.CSS_SELECTOR, "input[data-ng-click='catalogFilter.submit()']")
    SORT_SELECT = (By.ID, "Sorting")

    PRODUCT_CARDS = (By.CSS_SELECTOR, "div.products-view-item")
    FIRST_PRODUCT_CARD = (By.CSS_SELECTOR, "div.products-view-item")
    FIRST_PRODUCT_TITLE = (By.CSS_SELECTOR, "div.products-view-item a.products-view-name-link, div.products-view-item .products-view-name a")
    FIRST_ADD_TO_CART_BTN = (By.CSS_SELECTOR, "div.products-view-item a.add-to-cart-product-view[data-cart-add]")
    CART_POPUP_MODAL = (By.CSS_SELECTOR, "div.cart-popup-content")
    CONTINUE_SHOPPING_BTN = (By.CSS_SELECTOR, "a[data-ng-click='cartPopup.close()']")

    HEADER_CART_LINK = (By.CSS_SELECTOR, "a.site-head-cart-link, a[href*='/cart']")

    @allure.step("Отфильтровать товары по производителю: {brand_name}")
    def filter_by_manufacturer(self, brand_name):
        self.click(self.MANUFACTURER_FILTER_HEADER)
        brand_checkbox = (
            By.XPATH,
            f"//label[.//span[contains(text(), '{brand_name}')]]",
        )
        self.click(brand_checkbox)
        self.click(self.APPLY_FILTER_BTN)
        time.sleep(2)

    @allure.step("Выбрать сортировку по значению: {sort_value}")
    def sort_by(self, sort_value):
        self.select_by_value(self.SORT_SELECT, sort_value)
        time.sleep(2)

    @allure.step("Получить название первого товара в списке")
    def get_first_product_title(self):
        card = self.find(self.FIRST_PRODUCT_CARD)
        img = card.find_element(By.TAG_NAME, "img")
        title = (img.get_attribute("title") or img.get_attribute("alt") or "").strip()
        if not title:
            title = card.find_element(By.CSS_SELECTOR, "a[title]").get_attribute("title").strip()
        return title

    @allure.step("Навести на первую карточку и добавить товар в корзину")
    def add_first_product_to_cart(self):
        self.hover(self.FIRST_PRODUCT_CARD)
        self.click(self.FIRST_ADD_TO_CART_BTN)
        self.find(self.CART_POPUP_MODAL)

    @allure.step("Перейти в корзину")
    def go_to_cart(self):
        self.open("https://griffonstyle.ru/cart")












