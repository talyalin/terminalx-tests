from pages.base_page import BasePage


class ProductPage(BasePage):

    __NAME = "[data-test-id=qa-pdp-name]"
    __PRICE = "[data-test-id=qa-pdp-price-final]"
    __SIZE = "[data-test-id=qa-size-item]"
    __ADD_TO_CART_BTN = "[data-test-id=qa-add-to-cart-button]"
    __SIZE_ERROR = "[class*=error-text]"
    __CART_ICON = "[data-test-id=qa-link-minicart]"

    def get_name(self):
        return self.get_text(self.__NAME)

    def get_price(self):
        return self.to_number(self.get_text(self.__PRICE))

    def get_first_size(self):
        return self.get_text(self.__SIZE)

    def choose_first_size(self):
        self.click(self.__SIZE)

    def click_add_to_cart(self):
        self.click(self.__ADD_TO_CART_BTN)

    def is_size_error_visible(self):
        return self.is_visible(self.__SIZE_ERROR)

    def is_cart_count(self, count):
        return self.is_text_visible(self.__CART_ICON, count)
