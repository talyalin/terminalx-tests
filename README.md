# TERMINAL X – Automated Website Tests

This project automatically tests [TERMINAL X](https://www.terminalx.com/women), an Israeli online fashion store. The tests open a real browser, use the site the way a customer would, and check that it behaves as expected.

There are **25 tests**, covering the main path of a shopper: entering the site, finding a product, choosing it and adding it to the cart.

**Built with:** Python, Playwright (controls the browser) and pytest (runs the tests and reports the results).

**See the results:** [my portfolio website, with a test running, the code in PyCharm and the full test suite](https://talyalin.github.io/terminalx-tests/)

## What is tested

### Main page and navigation – 8 tests

| Test | What it checks |
|---|---|
| `test_title` | The page title contains the name of the store |
| `test_logo` | The logo is shown |
| `test_open_men` | The menu link opens the men's department |
| `test_open_kids` | The menu link opens the kids' department |
| `test_open_brands` | The menu link opens the brands page |
| `test_open_beauty` | The menu link opens the beauty department |
| `test_footer_links` | The shipping and returns links are shown at the bottom of the page |
| `test_wrong_address` | An address that does not exist shows a "page not found" message |

### Search – 3 tests

| Test | What it checks |
|---|---|
| `test_search_field_opens` | Clicking the search icon opens the search field |
| `test_search_brand` | Searching for "nike" shows products |
| `test_search_unknown_word` | Searching for a meaningless word still opens the search results page |

### Product list – 5 tests

These tests use the women's tops category.

| Test | What it checks |
|---|---|
| `test_products_are_shown` | The category shows products |
| `test_product_has_name_and_price` | The first product has a name and a price |
| `test_sort_low_to_high` | After sorting, the first 5 products go from cheap to expensive |
| `test_sort_high_to_low` | After sorting, the first 5 products go from expensive to cheap |
| `test_open_tshirts` | The T-shirts sub-category opens and shows products |

### Product page – 2 tests

| Test | What it checks |
|---|---|
| `test_product_details` | The page shows a name, a price and an "add to cart" button |
| `test_size_is_required` | Adding to the cart without choosing a size shows an error message |

### Shopping cart – 4 tests

| Test | What it checks |
|---|---|
| `test_new_cart_is_empty` | A new visitor has an empty cart |
| `test_add_product` | An added product appears in the cart, and the total equals its price |
| `test_change_quantity` | Changing the quantity to 2 doubles the total |
| `test_remove_product` | Removing the product leaves the cart empty |

### Login and registration – 3 tests

| Test | What it checks |
|---|---|
| `test_login_window_opens` | The login window opens with email and password fields |
| `test_empty_login` | Logging in with empty fields shows two "required field" errors |
| `test_register_tab` | The registration tab opens and shows the first name field |

## How the tests work

- Every test starts with a new browser page and an empty cart, so the tests do not affect each other.
- The cart tests choose a product while they run. They look for one that is in stock and not on sale, because a sale could change the expected total.
- A test passes only if the site shows the expected result. Otherwise it fails and pytest shows which check failed.

## What is not tested

- **Payment and checkout** – this is a live store, so the tests never place an order.
- **Logging in with a real account and completing registration** – no personal details are used, and registration is protected by reCAPTCHA.
- **Mobile and other browsers** – the tests run in Chromium, at desktop size.

## Project structure

The project uses the **Page Object Model**: each page of the site has its own class, separate from the tests. If the site's design changes, only that class needs an update.

```
pages/              one class for each page of the site
  base_page.py      shared actions: click, type, read text
  main_page.py      main page, menu, search and footer
  category_page.py  product list and sorting
  product_page.py   single product
  cart_page.py      shopping cart
  login_page.py     login and registration window
tests/              the tests, one file for each area
  conftest.py       browser and video settings
  base_test.py      prepares every test: opens the site and creates the page objects
test_cases.json     the priority, type, steps and expected result of each test
build_site.py       runs the tests and updates the website
website/            the website: a test running, the code in PyCharm and the test suite
```

## How to run

Requires Python 3.10 or newer. Run these commands in the project folder:

```
pip install -r requirements.txt
playwright install chromium
pytest
```

The browser opens on the screen and runs slowly on purpose, so the steps can be followed.

To run only one area, for example the cart: `pytest tests/test_cart.py`

## The website

The website is created on GitHub, not on a personal computer. In the **Actions** tab, choose **Build website** and then **Run workflow**. GitHub runs all 25 tests, updates the results in the test suite, records the "Add a product" test and publishes the website. A test that fails is shown as failed.

The first tab also shows a recording of the shopping cart tests running in PyCharm. It appears when the file `website/pycharm.mp4` exists.

This is a live site whose design and products change, so a failed test can mean a problem on the site or a test that needs an update.
