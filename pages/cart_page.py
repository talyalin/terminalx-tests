from pages.base_page import BasePage


class CartPage(BasePage):

    __EMPTY_CART = "[class*=cart-empty]"
    __PRODUCT_NAME = "[data-test-id=qa-cart-product-name]"
    __QUANTITY_LIST = "main select"
    __REMOVE_BTN = "main [class*=remove_]"
    __TOTAL = "[data-test-id=qa-order-totals-total-order]"

    def open(self):
        self.go_to("/checkout/cart")

    def is_empty(self):
        return self.is_visible(self.__EMPTY_CART)

    def get_product_name(self):
        return self.get_text(self.__PRODUCT_NAME)

    def get_total(self):
        return self.get_price(self.__TOTAL)

    def change_quantity(self, quantity):
        self.page.locator(self.__QUANTITY_LIST).select_option(quantity)

    def wait_for_total(self, total):
        self.wait_for_text(self.__TOTAL, f"{total:,.2f}")

    def remove_product(self):
        self.click(self.__REMOVE_BTN)
