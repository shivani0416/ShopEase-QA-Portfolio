
import re

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.cart_page import CartPage


GREY_JACKET_URL = (
    "https://sauce-demo.myshopify.com/"
    "collections/frontpage/products/grey-jacket"
)


def get_cart_count(driver):
    body_text = driver.find_element(By.TAG_NAME, "body").text

    match = re.search(r"My Cart\s*\((\d+)\)", body_text)

    if match:
        return int(match.group(1))

    return 0


def add_grey_jacket_to_cart(driver):
    driver.get(GREY_JACKET_URL)

    wait = WebDriverWait(driver, 15)

    # Wait for the Add to Cart button using its inspected ID.
    add_button = wait.until(
        EC.element_to_be_clickable((By.ID, "add"))
    )

    # Record the cart count before clicking.
    previous_count = get_cart_count(driver)

    add_button.click()

    # Wait until the cart count increases.
    wait.until(
        lambda current_driver:
        get_cart_count(current_driver) > previous_count
    )

    print(
        "Cart count successfully updated:",
        get_cart_count(driver)
    )


def test_add_single_product_to_cart(driver):
    add_grey_jacket_to_cart(driver)

    cart = CartPage(driver)
    cart.open_cart()

    actual_names = cart.get_product_names()
    actual_quantities = cart.get_quantities()
    actual_prices = cart.get_unit_prices()
    actual_totals = cart.get_line_totals()

    print("Cart Products:", actual_names)
    print("Quantities:", actual_quantities)
    print("Unit Prices:", actual_prices)
    print("Line Totals:", actual_totals)

    assert any("Grey jacket" in name for name in actual_names)
    assert actual_quantities == ["1"]
    assert actual_prices == ["£55.00"]
    assert actual_totals == ["£55.00"]


def test_add_same_product_twice(driver):
    add_grey_jacket_to_cart(driver)
    add_grey_jacket_to_cart(driver)

    cart = CartPage(driver)
    cart.open_cart()

    actual_quantities = cart.get_quantities()
    actual_totals = cart.get_line_totals()

    print("Quantities after adding twice:", actual_quantities)
    print("Line Totals:", actual_totals)

    assert actual_quantities == ["2"]
    assert actual_totals == ["£110.00"]


def test_update_product_quantity(driver):
    add_grey_jacket_to_cart(driver)

    cart = CartPage(driver)
    cart.open_cart()

    cart.update_quantity("Grey jacket", 2)

    actual_quantities = cart.get_quantities()
    actual_totals = cart.get_line_totals()

    print("Updated Quantities:", actual_quantities)
    print("Updated Line Totals:", actual_totals)

    assert actual_quantities == ["2"]
    assert actual_totals == ["£110.00"]


def test_remove_product_from_cart(driver):
    add_grey_jacket_to_cart(driver)

    cart = CartPage(driver)
    cart.open_cart()

    assert any(
        "Grey jacket" in name
        for name in cart.get_product_names()
    )

    cart.remove_product("Grey jacket")

    assert cart.is_cart_empty()
    assert cart.get_product_rows() == []

    print("Product removed successfully. Cart is empty.")


def test_empty_cart_message(driver):
    cart = CartPage(driver)
    cart.open_cart()

    assert cart.is_cart_empty()
    assert cart.get_product_rows() == []

    print("Empty cart message verified successfully.")
