import pytest

from pages.cart_page import CartPage
from pages.category_page import CategoryPage
from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.product_page import ProductPage


@pytest.fixture
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "base_url": "https://www.terminalx.com",
        "viewport": {"width": 1440, "height": 900},
        "record_video_size": {"width": 1280, "height": 800},
    }


@pytest.fixture(autouse=True)
def setup_pages(request, page):
    request.cls.page = page
    request.cls.page.goto("https://www.terminalx.com/women")
    request.cls.main_page = MainPage(request.cls.page)
    request.cls.category_page = CategoryPage(request.cls.page)
    request.cls.product_page = ProductPage(request.cls.page)
    request.cls.cart_page = CartPage(request.cls.page)
    request.cls.login_page = LoginPage(request.cls.page)
