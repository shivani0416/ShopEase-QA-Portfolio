
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.checkout_page import CheckoutPage


GREY_JACKET_URL = (
    "https://sauce-demo.myshopify.com/"
    "collections/frontpage/products/grey-jacket"
)

CART_URL = "https://sauce-demo.myshopify.com/cart"


def test_checkout_order_summary(driver):

    wait = WebDriverWait(driver, 30)

    # Step 1: Open the Grey jacket product page.
    driver.get(GREY_JACKET_URL)

    # Step 2: Add Grey jacket to the cart.
    add_button = wait.until(
        EC.element_to_be_clickable((By.ID, "add"))
    )
    add_button.click()

    # Step 3: Wait until the cart count becomes 1.
    wait.until(
        EC.text_to_be_present_in_element(
            (By.TAG_NAME, "body"),
            "My Cart (1)"
        )
    )

    print("Grey jacket successfully added to cart.")

    # Step 4: Open the cart.
    driver.get(CART_URL)

    # Step 5: Verify Grey jacket is present in the cart.
    wait.until(
        EC.text_to_be_present_in_element(
            (By.TAG_NAME, "body"),
            "Grey jacket"
        )
    )

    # Step 6: Click the Checkout button.
    checkout_button = wait.until(
        EC.element_to_be_clickable((By.ID, "checkout"))
    )
    checkout_button.click()

    # Step 7: Verify checkout page and order summary.
    checkout = CheckoutPage(driver)
    checkout.wait_for_checkout_page()

    product_name = checkout.get_product_name()
    quantity = checkout.get_product_quantity()
    total = checkout.get_grand_total()

    print("Product:", product_name)
    print("Quantity:", quantity)
    print("Order total:", total)

    # Step 8: Assertions.
    assert product_name == "Grey jacket"
    assert quantity == "1"
    assert total == "£55.00"

    print(
        "TC_080: Checkout order summary verified successfully!"
    )
