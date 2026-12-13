

import allure
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

class BasePage:
    def __init__(self, driver, timeout=15):
        self.driver=driver
        self.timeout=timeout

    @allure.step("Открыть страницу: {url}")
    def open(self,url):
        self.driver.get(url)

    @allure.step("Найти элемент: {locator}")
    def find(self, locator, timeout=None):
        wait_time=timeout or self.timeout
        element=WebDriverWait(self.driver, wait_time).until(
            EC.visibility_of_element_located(locator)
        )
        try:
            self.driver.execute_script(
                "arguments[0].scrollIntoView({block: 'center'});", element
            )
        except Exception:
            pass
        return element
    @allure.step("найти список элементов: {locator}")
    def find_all(self, locator, timeout=None):
        wait_time=timeout or self.timeout
        return WebDriverWait(self.driver, wait_time).until(
            EC.presence_of_all_elements_located(locator)
        )
    @allure.step("Кликнуть по элементу: {locator}")
    def click(self, locator, timeout=20):
        self.find(locator, timeout)
        element=WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )
        element.click()
        return element
    @allure.step("Ввести текст '{text}' в элемент: {locator}")
    def send_keys(self, locator, text, press_enter=False):
        element=self.find(locator)
        element.clear()
        element.send_keys(text)
        if press_enter:
            element.send_keys(Keys.ENTER)
        return element
    @allure.step("Выбрать значение '{value}' в списке: {locator}")
    def select_by_value(self, locator, value):
        element=self.find(locator)
        select=Select(element)
        select.select_by_value(value)
        return element
    @allure.step("Получить текст элемента: {locator}")
    def get_text(self, locator):
        element=self.find(locator)
        return element.text.strip()
    @allure.step("Прикрепить скриншот '{name}'  Allure-отчёт")
    def attach_screenshot(self, name="screenshot"):
        allure.attach(
            self.driver.get_screenshot_as_png(),
            name=name,
            attachment_type=allure.attachment_type.PNG,
        )
    @allure.step("Навести курсор на элемент: {locator}")
    def hover(self,locator):
        element=self.find(locator)
        ActionChains(self.driver).move_to_element(element).perform()
        return element








