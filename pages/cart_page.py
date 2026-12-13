
import time
import allure
from pages.base_page import *

class CartPage(BasePage):
    Cart_title=(By.CSS_SELECTOR, "h1.cart-title")
    Cart_item_names=(By.CSS_SELECTOR, "a.cart-full-name-link")
    remove_item_buttons=(By.CSS_SELECTOR, "table.cart-full tbody tr td:last-child a, table.cart-full tbody tr [data-ng-click*='remove']",)
    Clear_cart_btn=(By.CSS_SELECTOR, "a[data-ng-click='cartFull.clear()']")
    Empty_cart_message=(By.CSS_SELECTOR, "div.cart-full-empty")
    @allure.step("Получить список названий всех товаров в корзине")
    def get_cart_item_names(self):
        elements=self.find_all(self.Cart_item_names)
        return [el.text.strip() for el in elements if el.text.strip()]
    @allure.step("проверить что товар '{expected_name}' есть в корзине")
    def is_product_in_cart(self, expected_name):
        names=self.get_cart_item_names()
        return any(expected_name.lower() in name.lower() for name in names)
    @allure.step("Удалить добавленный товар из корзины")
    def remove_first_item(self):
        self.click(self.remove_item_buttons)
        time.sleep(1)
    @allure.step("Получить заголовок страницы корзины")
    def get_page_title(self):
        return self.get_text(self.Cart_title)
    @allure.step("Полностью очистить корзину кнопкой 'Удалить всё'")
    def clear_cart(self):
        self.click(self.Clear_cart_btn)
        time.sleep(1)
    @allure.step("Проверить что корзина пуста")
    def is_cart_empty(self):
        try:
            self.find(self.Empty_cart_message,timeout=5)
            return True
        except Exception:
            return len(self.driver.find_elements(*self.Cart_item_names))==0




















