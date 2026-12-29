from pages.base_page import BasePage


class CartPage(BasePage):

    __EMPTY_CART = "[class*=cart-empty]"
    __PRODUCT_NAME = "[data-test-id=qa-cart-product-name]"
    __SIZE = "main [data-test-id=qa-item-size-value]"
    __QUANTITY_LIST = "main select"
    __REMOVE_BTN = "main [class*=remove_]"
    __TOTAL = "[data-test-id=qa-order-totals-total-order]"
    __CHECKOUT_BTN = "[data-test-id=qa-proceed-to-checkout-button]"

    def open(self):
        self.go_to("/checkout/cart")

    def is_empty(self):
        return self.is_visible(self.__EMPTY_CART)

    def get_product_names(self):
        return self.get_all_texts(self.__PRODUCT_NAME)

    def get_size(self):
        return self.get_text(self.__SIZE)

    def is_total(self, total):
        return self.is_text_visible(self.__TOTAL, f"{total:,.2f}")

    def change_quantity(self, quantity):
        self.highlight(self.__QUANTITY_LIST)
        self.page.locator(self.__QUANTITY_LIST).select_option(quantity)

    def remove_product(self):
        self.click(self.__REMOVE_BTN)

    def click_checkout(self):
        self.click(self.__CHECKOUT_BTN)
