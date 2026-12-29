import tempfile

from selenium import webdriver
from selenium.webdriver.chrome.options import Options

import re

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.cart_page import CartPage
from pages.home_page import HomePage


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

    add_button = wait.until(
        EC.element_to_be_clickable((By.ID, "add"))
    )

    previous_count = get_cart_count(driver)

    add_button.click()

    wait.until(
        lambda current_driver:
        get_cart_count(current_driver) > previous_count
    )

    print(
        "Cart count successfully updated:",
        get_cart_count(driver)
    )

def create_chrome_with_profile(profile_dir):
    options = Options()
    options.add_argument(f"--user-data-dir={profile_dir}")

    return webdriver.Chrome(options=options)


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


# TC_075: Verify cart items remain after page refresh.
def test_cart_persistence_after_refresh(driver):
    add_grey_jacket_to_cart(driver)

    cart = CartPage(driver)
    cart.open_cart()

    assert any(
        "Grey jacket" in name
        for name in cart.get_product_names()
    )

    print("Product verified before refresh.")

    driver.refresh()

    WebDriverWait(driver, 15).until(
        lambda current_driver:
        len(cart.get_product_rows()) > 0
    )

    actual_names = cart.get_product_names()
    actual_quantities = cart.get_quantities()
    actual_prices = cart.get_unit_prices()
    actual_totals = cart.get_line_totals()

    print("Products after refresh:", actual_names)
    print("Quantities after refresh:", actual_quantities)
    print("Unit Prices after refresh:", actual_prices)
    print("Line Totals after refresh:", actual_totals)

    assert any("Grey jacket" in name for name in actual_names)
    assert actual_quantities == ["1"]
    assert actual_prices == ["£55.00"]
    assert actual_totals == ["£55.00"]

    print("TC_075: Cart persistence after refresh verified successfully!")


# TC_076: Verify cart items remain while moving between pages.
def test_cart_persistence_while_navigating_between_pages(driver):
    # Step 1: Add Grey jacket to the cart.
    add_grey_jacket_to_cart(driver)

    cart = CartPage(driver)

    # Step 2: Open the full cart page.
    cart.open_cart()

    # Verify the product before navigating away.
    initial_names = cart.get_product_names()

    assert any("Grey jacket" in name for name in initial_names)

    print("Grey jacket verified before navigation.")

    # Step 3: Navigate back to the homepage using the Home link.
    home = HomePage(driver)

    home_link = WebDriverWait(driver, 15).until(
        EC.element_to_be_clickable(HomePage.HOME_LINK)
    )

    home_link.click()

    WebDriverWait(driver, 15).until(
        EC.url_to_be(HomePage.URL)
    )

    assert home.is_logo_visible()
    print("Successfully navigated back to the homepage.")

    # Step 4: Open the cart again.
    cart.open_cart()

    WebDriverWait(driver, 15).until(
        lambda current_driver:
        len(cart.get_product_rows()) > 0
    )

    # Step 5: Verify that the cart contents are retained.
    actual_names = cart.get_product_names()
    actual_quantities = cart.get_quantities()
    actual_prices = cart.get_unit_prices()
    actual_totals = cart.get_line_totals()

    print("Products after navigation:", actual_names)
    print("Quantities after navigation:", actual_quantities)
    print("Unit Prices after navigation:", actual_prices)
    print("Line Totals after navigation:", actual_totals)

    assert any("Grey jacket" in name for name in actual_names)
    assert actual_quantities == ["1"]
    assert actual_prices == ["£55.00"]
    assert actual_totals == ["£55.00"]

    print(
        "TC_076: Cart persistence while navigating between pages "
        "verified successfully!"
    )

# TC_077: Verify cart items remain after closing and reopening the browser.
def test_cart_persistence_after_browser_restart():

    with tempfile.TemporaryDirectory(
        prefix="shopease_tc077_"
    ) as profile_dir:

        first_driver = None
        second_driver = None

        try:
            # Step 1: Launch the first browser.
            first_driver = create_chrome_with_profile(profile_dir)

            # Step 2: Add Grey jacket to the cart.
            add_grey_jacket_to_cart(first_driver)

            cart = CartPage(first_driver)
            cart.open_cart()

            assert any(
                "Grey jacket" in name
                for name in cart.get_product_names()
            )

            print("Grey jacket verified before closing browser.")

            # Step 3: Close the first browser completely.
            first_driver.quit()
            first_driver = None

            print("First browser closed successfully.")

            # Step 4: Reopen Chrome using the SAME profile.
            second_driver = create_chrome_with_profile(profile_dir)

            print("Browser reopened using the same profile.")

            # Step 5: Open the cart again.
            cart = CartPage(second_driver)
            cart.open_cart()

            WebDriverWait(second_driver, 15).until(
                lambda current_driver:
                len(cart.get_product_rows()) > 0
            )

            # Step 6: Verify the retained cart contents.
            actual_names = cart.get_product_names()
            actual_quantities = cart.get_quantities()
            actual_prices = cart.get_unit_prices()
            actual_totals = cart.get_line_totals()

            print("Products after browser restart:", actual_names)
            print("Quantities:", actual_quantities)
            print("Unit Prices:", actual_prices)
            print("Line Totals:", actual_totals)

            assert any(
                "Grey jacket" in name
                for name in actual_names
            )

            assert actual_quantities == ["1"]
            assert actual_prices == ["£55.00"]
            assert actual_totals == ["£55.00"]

            print(
                "TC_077: Cart persistence after browser restart "
                "verified successfully!"
            )

        finally:
            # Always close browsers, even if an assertion fails.
            if first_driver is not None:
                first_driver.quit()

            if second_driver is not None:
                second_driver.quit()


# TC_078: Verify cart items remain when the website is opened in two browser tabs.
def test_cart_persistence_across_two_tabs(driver):

    # Step 1: Add Grey jacket in the first tab.
    add_grey_jacket_to_cart(driver)

    first_tab = driver.current_window_handle

    cart = CartPage(driver)
    cart.open_cart()

    # Verify the product in the first tab.
    first_tab_names = cart.get_product_names()

    assert any(
        "Grey jacket" in name
        for name in first_tab_names
    )

    print("Grey jacket verified in the first tab.")

    # Step 2: Open a second tab.
    driver.switch_to.new_window("tab")

    second_tab = driver.current_window_handle

    assert first_tab != second_tab
    assert len(driver.window_handles) == 2

    print("Second browser tab opened successfully.")

    # Step 3: Open the ShopEase homepage in the second tab.
    home = HomePage(driver)
    home.open()

    WebDriverWait(driver, 15).until(
        EC.url_to_be(HomePage.URL)
    )

    # Step 4: Open the full cart page in the second tab.
    cart.open_cart()

    WebDriverWait(driver, 15).until(
        lambda current_driver:
        len(cart.get_product_rows()) > 0
    )

    # Step 5: Verify the cart contents in the second tab.
    actual_names = cart.get_product_names()
    actual_quantities = cart.get_quantities()
    actual_prices = cart.get_unit_prices()
    actual_totals = cart.get_line_totals()

    print("Products in second tab:", actual_names)
    print("Quantities:", actual_quantities)
    print("Unit Prices:", actual_prices)
    print("Line Totals:", actual_totals)

    assert any(
        "Grey jacket" in name
        for name in actual_names
    )

    assert actual_quantities == ["1"]
    assert actual_prices == ["£55.00"]
    assert actual_totals == ["£55.00"]

    # Confirm both tabs are still open.
    assert len(driver.window_handles) == 2

    print(
        "TC_078: Cart persistence across two browser tabs "
        "verified successfully!"
    )


# TC_079: Verify the Continue Shopping link navigates to the product catalogue.
def test_continue_shopping_from_cart(driver):
    # Step 1: Add Grey jacket to the cart.
    add_grey_jacket_to_cart(driver)

    cart = CartPage(driver)

    # Step 2: Open the full cart page.
    cart.open_cart()

    # Step 3: Verify that Grey jacket is present before navigating.
    actual_names = cart.get_product_names()

    assert any(
        "Grey jacket" in name
        for name in actual_names
    )

    print("Grey jacket verified in the cart before clicking Continue Shopping.")

    # Step 4: Click the Continue Shopping link.
    cart.click_continue_shopping()

    # Step 5: Verify that the product catalogue opens.
    expected_url = "https://sauce-demo.myshopify.com/collections/all"

    WebDriverWait(driver, 15).until(
        EC.url_to_be(expected_url)
    )

    assert driver.current_url == expected_url

    print(
        "TC_079: Continue Shopping successfully navigated "
        "to the product catalogue!"
    )

