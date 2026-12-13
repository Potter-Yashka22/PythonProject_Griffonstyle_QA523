
import allure
from pages.main_page import MainPage
from pages.promo_sale_page import PromoSalePage
from pages.cart_page import CartPage


@allure.suite("E2E Tests (POM)")
@allure.feature("Распродажа сантехники AXA и S.D.R.")
@allure.title("Фильтрация, сортировка и добавление акционного товара в корзину")
def test_promo_sale_add_to_cart(login_akakiy):
    driver = login_akakiy

    main_page = MainPage(driver)
    promo_page = PromoSalePage(driver)
    cart_page = CartPage(driver)

    try:
        main_page.go_to_axa_sdr()

        promo_page.filter_by_manufacturer("S.D.R. Ceramiche")
        promo_page.sort_by("AscByPrice")

        product_title = promo_page.get_first_product_title()
        assert product_title, "Не удалось получить название первого товара на странице"

        promo_page.add_first_product_to_cart()

        promo_page.go_to_cart()
        assert "/cart" in driver.current_url, f"Ожидался /cart, текущий URL: {driver.current_url}"
        assert cart_page.get_page_title() == "Корзина", (
            f"Ожидался заголовок 'Корзина', получили: '{cart_page.get_page_title()}'"
        )
        assert cart_page.is_product_in_cart(product_title), (
            f"Товар '{product_title}' не найден в корзине! "
            f"Товары в корзине: {cart_page.get_cart_item_names()}"
        )

    finally:
        if "/cart" not in driver.current_url:
            promo_page.go_to_cart()
        cart_page.clear_cart()
        assert cart_page.is_cart_empty(), "Корзина не очистилась после нажатия 'Удалить всё'"






