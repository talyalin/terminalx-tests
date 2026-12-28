from pages.base_page import BasePage


class ProductPage(BasePage):

    __NAME = "[data-test-id=qa-pdp-name]"
    __PRICE = "[data-test-id=qa-pdp-price-final]"
    __FIRST_SIZE = "[data-test-id=qa-size-item] >> nth=0"
    __ADD_TO_CART_BTN = "[data-test-id=qa-add-to-cart-button]"
    __SIZE_ERROR = "[class*=error-text]"
    __CART_ICON = "[data-test-id=qa-link-minicart]"

    def get_name(self):
        return self.get_text(self.__NAME)

    def get_product_price(self):
        return self.get_price(self.__PRICE)

    def is_add_button_visible(self):
        return self.is_visible(self.__ADD_TO_CART_BTN)

    def click_add_to_cart(self):
        self.click(self.__ADD_TO_CART_BTN)

    def is_size_error_visible(self):
        return self.is_visible(self.__SIZE_ERROR)

    def add_to_cart(self):
        self.click(self.__FIRST_SIZE)
        self.click_add_to_cart()
        self.wait_for_text(self.__CART_ICON, "1")
