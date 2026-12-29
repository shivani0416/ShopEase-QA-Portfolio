from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import StaleElementReferenceException


class CartPage:

    CART_URL = "https://sauce-demo.myshopify.com/cart"

    CART_SECTION = (By.ID, "cart")
    PRODUCT_ROWS = (
        By.CSS_SELECTOR,
        "#cart form div.row:has(div.description)"
    )

    PRODUCT_IMAGES = (By.CSS_SELECTOR, "div.description img")
    UNIT_PRICE = (By.CSS_SELECTOR, "div.price")
    QUANTITY_INPUT = (By.NAME, "updates[]")
    LINE_TOTAL = (By.CSS_SELECTOR, "div.total span")
    REMOVE_LINK = (By.CSS_SELECTOR, "div.remove a")

    CONTINUE_SHOPPING_LINK = (
        By.CSS_SELECTOR,
        "div.continue-shopping a[href='/collections/all']"
    )

    EMPTY_CART_MESSAGE = (
        By.XPATH,
        "//section[@id='cart']//p"
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open_cart(self):
        self.driver.get(self.CART_URL)
        self.wait.until(
            EC.presence_of_element_located(self.CART_SECTION)
        )

    def get_product_rows(self):
        return self.driver.find_elements(*self.PRODUCT_ROWS)

    def get_product_names(self):
        rows = self.get_product_rows()

        return [
            row.find_element(*self.PRODUCT_IMAGES)
            .get_attribute("alt")
            for row in rows
        ]

    def get_quantities(self):
        rows = self.get_product_rows()

        return [
            row.find_element(*self.QUANTITY_INPUT)
            .get_attribute("value")
            for row in rows
        ]

    def get_unit_prices(self):
        rows = self.get_product_rows()

        return [
            row.find_element(*self.UNIT_PRICE).text.strip()
            for row in rows
        ]

    def get_line_totals(self):
        rows = self.get_product_rows()

        return [
            row.find_element(*self.LINE_TOTAL).text.strip()
            for row in rows
        ]

    def update_quantity(self, product_name, quantity):
        rows = self.get_product_rows()

        for row in rows:
            image_alt = row.find_element(
                *self.PRODUCT_IMAGES
            ).get_attribute("alt")

            if product_name.lower() in image_alt.lower():
                quantity_input = row.find_element(
                    *self.QUANTITY_INPUT
                )

                quantity_input.clear()
                quantity_input.send_keys(str(quantity))
                quantity_input.send_keys(Keys.ENTER)

                # Re-locate the input on every wait attempt.
                # The cart may refresh and replace the old element.
                def quantity_is_updated(driver):
                    try:
                        current_rows = self.get_product_rows()

                        for current_row in current_rows:
                            current_name = current_row.find_element(
                                *self.PRODUCT_IMAGES
                            ).get_attribute("alt")

                            if product_name.lower() in current_name.lower():
                                current_input = current_row.find_element(
                                    *self.QUANTITY_INPUT
                                )

                                return (
                                    current_input.get_attribute("value")
                                    == str(quantity)
                                )

                        return False

                    except StaleElementReferenceException:
                        return False

                self.wait.until(quantity_is_updated)
                return

        raise AssertionError(
            f"Product not found in cart: {product_name}"
        )

    def remove_product(self, product_name):
        rows = self.get_product_rows()

        for row in rows:
            image_alt = row.find_element(
                *self.PRODUCT_IMAGES
            ).get_attribute("alt")

            if product_name.lower() in image_alt.lower():
                remove_link = row.find_element(
                    *self.REMOVE_LINK
                )
                remove_link.click()
                return

        raise AssertionError(
            f"Product not found in cart: {product_name}"
        )

    def click_continue_shopping(self):
        continue_link = self.wait.until(
            EC.element_to_be_clickable(
                self.CONTINUE_SHOPPING_LINK
            )
        )
        continue_link.click()

    def is_cart_empty(self):
        message = self.wait.until(
            EC.visibility_of_element_located(
                self.EMPTY_CART_MESSAGE
            )
        )
        return "currently empty" in message.text.lower()
