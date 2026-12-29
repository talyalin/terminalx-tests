from tests.base_test import BaseTest


class TestProduct(BaseTest):

    def test_same_name_and_price_as_in_list(self):
        self.category_page.open()
        name = self.category_page.get_names()[0]
        price = self.category_page.get_prices()[0]

        self.category_page.open_product(0)

        assert self.product_page.get_name() == name
        assert self.product_page.get_price() == price

    def test_size_is_required(self):
        self.category_page.open()
        self.category_page.open_regular_product(0)
        self.product_page.click_add_to_cart()
        assert self.product_page.is_size_error_visible()

        self.cart_page.open()
        assert self.cart_page.is_empty()
