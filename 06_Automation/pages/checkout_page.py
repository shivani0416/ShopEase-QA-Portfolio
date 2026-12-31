import re

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckoutPage:

    PRODUCT_NAME = (
        By.XPATH,
        "//p[normalize-space()='Grey jacket']"
    )

    QUANTITY_BADGE = (
        By.XPATH,
        "//span[.//span[normalize-space()='Quantity']]"
    )

    GRAND_TOTAL = (
        By.XPATH,
        "//strong//span[@aria-label]"
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def wait_for_checkout_page(self):
        self.wait.until(
            EC.url_contains("/checkouts/")
        )

        self.wait.until(
            EC.visibility_of_element_located(
                self.PRODUCT_NAME
            )
        )

    def get_product_name(self):
        element = self.wait.until(
            EC.visibility_of_element_located(
                self.PRODUCT_NAME
            )
        )
        return element.text.strip()

    def get_product_quantity(self):
        element = self.wait.until(
            EC.visibility_of_element_located(
                self.QUANTITY_BADGE
            )
        )

        quantity_text = element.get_attribute("textContent")

        quantities = re.findall(r"\d+", quantity_text)

        if not quantities:
            raise AssertionError(
                "Product quantity could not be identified."
            )

        return quantities[-1]

    def get_grand_total(self):
        element = self.wait.until(
            EC.visibility_of_element_located(
                self.GRAND_TOTAL
            )
        )

        return element.get_attribute("aria-label")