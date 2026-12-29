# TERMINAL X – Automated Website Tests

This project automatically tests [TERMINAL X](https://www.terminalx.com/women), an Israeli online fashion store. The tests open a real browser, use the site the way a customer would, and check that it behaves as expected.

There are **29 tests**, covering the main path of a shopper: entering the site, finding a product, choosing it and adding it to the cart.

**Built with:** Python, Playwright (controls the browser) and pytest (runs the tests and reports the results).

**See the results:** [my portfolio website, with a test running, the code in PyCharm and the full test suite](https://talyalin.github.io/terminalx-tests/)

## What is tested

### Main page and navigation – 8 tests

| Test | What it checks |
|---|---|
| `test_title` | The page title contains the name of the store |
| `test_logo_returns_to_main_page` | Clicking the logo in the cart returns to the main page |
| `test_open_men` | The menu link opens the men's department with its content |
| `test_open_kids` | The menu link opens the kids' department with its content |
| `test_open_beauty` | The menu link opens the beauty department with its content |
| `test_open_shipping_page` | The footer link opens the shipping page |
| `test_open_returns_page` | The footer link opens the returns page |
| `test_wrong_address` | An address that does not exist shows a "page not found" message, and its button returns to the main page |

### Search – 3 tests

| Test | What it checks |
|---|---|
| `test_search_brand` | Searching for "nike" shows only products of Nike (and Jordan, a Nike brand) |
| `test_search_product` | Searching for "שמלה" (dress) shows a dress first |
| `test_search_unknown_word` | Searching for a meaningless word opens the results page for that word |

### Product list – 5 tests

These tests use the women's tops category.

| Test | What it checks |
|---|---|
| `test_every_product_has_name_and_price` | Every product on the page has a name and a price |
| `test_sort_low_to_high` | After sorting, all prices on the page go from cheap to expensive |
| `test_sort_high_to_low` | After sorting, all prices on the page go from expensive to cheap |
| `test_filter_by_brand` | After choosing a brand, only products of that brand are shown |
| `test_open_tshirts` | The T-shirts sub-category opens and shows products |

### Product page – 2 tests

| Test | What it checks |
|---|---|
| `test_same_name_and_price_as_in_list` | The product page shows the same name and price as the product list |
| `test_size_is_required` | Adding to the cart without a size shows an error, and the cart stays empty |

### Shopping cart – 7 tests

| Test | What it checks |
|---|---|
| `test_new_cart_is_empty` | A new visitor has an empty cart |
| `test_add_product` | The cart shows the product that was added, with the right size and total |
| `test_add_two_products` | With two different products, the total is the sum of their prices |
| `test_change_quantity` | Changing the quantity to 2 doubles the total |
| `test_remove_product` | Removing the product leaves the cart empty |
| `test_cart_is_saved_after_refresh` | The product stays in the cart after refreshing the page |
| `test_guest_must_login_before_checkout` | A visitor who is not logged in is asked to log in before checkout |

### Login and registration – 4 tests

| Test | What it checks |
|---|---|
| `test_login_window_opens` | The login window opens with email and password fields |
| `test_empty_login` | Logging in with empty fields shows two "required field" errors |
| `test_login_with_invalid_email` | An email in a wrong format shows an error |
| `test_empty_registration` | Registering with an empty form shows an error for all 6 required fields |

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
  base_page.py      shared actions: click, type, read text, check what is shown
  main_page.py      main page, menu, search and footer
  category_page.py  product list and sorting
  product_page.py   single product
  cart_page.py      shopping cart
  login_page.py     login and registration window
tests/              the tests, one file for each area
  conftest.py       prepares every test: opens the site and creates the page objects
  base_test.py      the list of page objects every test can use
```

## How to run

Requires Python 3.10 or newer. Run these commands in the project folder:

```
pip install -r requirements.txt
playwright install chromium
pytest
```

The browser opens on the screen and runs slowly on purpose, and every element is highlighted before it is used, so the steps can be followed. All the tests take about 6 minutes.

To change the speed, edit the `--slowmo` number in `pytest.ini` (1500 is a second and a half between actions).

To run only one area, for example the cart: `pytest tests/test_cart.py`

This is a live site whose design and products change, so a failed test can mean a problem on the site or a test that needs an update.
