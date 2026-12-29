from tests.base_test import BaseTest


class TestCart(BaseTest):

    def add_product(self, number):
        self.category_page.open()
        self.category_page.open_regular_product(number)
        self.name = self.product_page.get_name()
        self.price = self.product_page.get_price()
        self.size = self.product_page.get_first_size()
        self.product_page.choose_first_size()
        self.product_page.click_add_to_cart()

    def add_one_product_and_open_cart(self):
        self.add_product(0)
        assert self.product_page.is_cart_count("1")
        self.cart_page.open()

    def test_new_cart_is_empty(self):
        self.cart_page.open()
        assert self.cart_page.is_empty()

    def test_add_product(self):
        self.add_one_product_and_open_cart()
        assert self.cart_page.get_product_names() == [self.name]
        assert self.cart_page.get_size() == self.size
        assert self.cart_page.is_total(self.price)

    def test_add_two_products(self):
        self.add_product(0)
        assert self.product_page.is_cart_count("1")
        first_price = self.price

        self.add_product(1)
        assert self.product_page.is_cart_count("2")
        second_price = self.price

        self.cart_page.open()
        assert len(self.cart_page.get_product_names()) == 2
        assert self.cart_page.is_total(first_price + second_price)

    def test_change_quantity(self):
        self.add_one_product_and_open_cart()
        self.cart_page.change_quantity("2")
        assert self.cart_page.is_total(self.price * 2)

    def test_remove_product(self):
        self.add_one_product_and_open_cart()
        self.cart_page.remove_product()
        assert self.cart_page.is_empty()

    def test_cart_is_saved_after_refresh(self):
        self.add_one_product_and_open_cart()
        self.page.reload()
        assert self.cart_page.get_product_names() == [self.name]

    def test_guest_must_login_before_checkout(self):
        self.add_one_product_and_open_cart()
        self.cart_page.click_checkout()
        assert self.login_page.is_email_visible()
