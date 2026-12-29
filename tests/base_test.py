from playwright.sync_api import Page

from pages.cart_page import CartPage
from pages.category_page import CategoryPage
from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.product_page import ProductPage


class BaseTest:
    page: Page
    main_page: MainPage
    category_page: CategoryPage
    product_page: ProductPage
    cart_page: CartPage
    login_page: LoginPage
