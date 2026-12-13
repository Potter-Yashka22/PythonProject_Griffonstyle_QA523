

import allure
from pages.base_page import *



class MainPage(BasePage):
    URL="https://griffonstyle.ru/"
    Promo_menu_link=By.CSS_SELECTOR, "a.menu-general-root-link[href*='/categories/sale']"
    Axa_sdr_submenu_link=(By.CSS_SELECTOR, "a.sub-item-color[href*='rasprodazha-santekhniki-axa-i-s-d-r']")
    @allure.step("Открыть главную страницу")
    def open_main(self):
        self.open(self.URL)
    @allure.step("Навести на 'Акция' и перейти в 'Распродажа сантехники AXA и S.D.R.'")
    def go_to_axa_sdr(self):
        self.hover(self.Promo_menu_link)
        self.click(self.Axa_sdr_submenu_link)

















