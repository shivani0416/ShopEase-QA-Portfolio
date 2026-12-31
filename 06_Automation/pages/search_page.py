
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException


class SearchPage:

    HOME_URL = "https://sauce-demo.myshopify.com/"

    SEARCH_INPUT = (By.ID, "search-field")
    SEARCH_BUTTON = (By.ID, "search-submit")

    RESULT_PRODUCT_NAMES = (
        By.CSS_SELECTOR,
        "section.product-grid h3"
    )

    RESULT_PRODUCT_PRICES = (
        By.CSS_SELECTOR,
        "section.product-grid h4"
    )

    NO_RESULTS_MESSAGE = (By.ID, "keyword")

    EMPTY_SEARCH_MESSAGE = (
        By.XPATH,
        "//p[contains(., 'No search performed')]"
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open_homepage(self):
        self.driver.get(self.HOME_URL)

        self.wait.until(
            EC.presence_of_element_located(self.SEARCH_INPUT)
        )

    def enter_search_term(self, search_term):
        search_box = self.wait.until(
            EC.element_to_be_clickable(self.SEARCH_INPUT)
        )

        search_box.clear()
        search_box.send_keys(search_term)

    def click_search(self):
        search_button = self.wait.until(
            EC.element_to_be_clickable(self.SEARCH_BUTTON)
        )

        search_button.click()

    def search_product(self, search_term):
        self.open_homepage()
        self.enter_search_term(search_term)
        self.click_search()

    def get_result_product_names(self, expected_count=None):

        def wait_for_search_results(driver):
            try:
                products = driver.find_elements(
                    *self.RESULT_PRODUCT_NAMES
                )

                product_names = [
                    product.text.strip()
                    for product in products
                    if product.is_displayed()
                    and product.text.strip()
                ]

                if expected_count is not None:
                    if len(product_names) >= expected_count:
                        return {
                            "status": "products",
                            "names": product_names
                        }
                elif product_names:
                    return {
                        "status": "products",
                        "names": product_names
                    }

                messages = driver.find_elements(
                    *self.NO_RESULTS_MESSAGE
                )

                for message in messages:
                    message_text = message.text.strip()

                    if (
                        message.is_displayed()
                        and "No results found" in message_text
                    ):
                        return {
                            "status": "no_results",
                            "names": []
                        }

                return False

            except StaleElementReferenceException:
                return False

        result = self.wait.until(wait_for_search_results)

        return result["names"]

    def get_result_product_prices(self):
        prices = self.driver.find_elements(
            *self.RESULT_PRODUCT_PRICES
        )

        return [
            price.text.strip()
            for price in prices
            if price.is_displayed()
        ]

    def get_no_results_message(self):
        message = self.wait.until(
            EC.visibility_of_element_located(
                self.NO_RESULTS_MESSAGE
            )
        )

        return message.text.strip()

    def get_empty_search_message(self):
        message = self.wait.until(
            EC.visibility_of_element_located(
                self.EMPTY_SEARCH_MESSAGE
            )
        )

        return message.text.strip()
