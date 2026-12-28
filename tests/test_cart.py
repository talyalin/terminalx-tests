from tests.base_test import BaseTest


class TestCart(BaseTest):

    def open_cart_with_product(self):
        self.category_page.open()
        self.category_page.open_regular_product()
        self.name = self.product_page.get_name()
        self.price = self.product_page.get_product_price()
        self.product_page.add_to_cart()
        self.cart_page.open()

    def test_new_cart_is_empty(self):
        self.cart_page.open()
        assert self.cart_page.is_empty()

    def test_add_product(self):
        self.open_cart_with_product()
        assert self.cart_page.get_product_name() == self.name
        assert self.cart_page.get_total() == self.price

    def test_change_quantity(self):
        self.open_cart_with_product()
        self.cart_page.change_quantity("2")
        self.cart_page.wait_for_total(self.price * 2)

    def test_remove_product(self):
        self.open_cart_with_product()
        self.cart_page.remove_product()
        assert self.cart_page.is_empty()
