import pytest

from pages.cart_page import CartPage
from pages.category_page import CategoryPage
from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.product_page import ProductPage


class BaseTest:

    @pytest.fixture(autouse=True)
    def setup(self, page):
        self.page = page
        self.main_page = MainPage(page)
        self.category_page = CategoryPage(page)
        self.product_page = ProductPage(page)
        self.cart_page = CartPage(page)
        self.login_page = LoginPage(page)
        self.main_page.open()
