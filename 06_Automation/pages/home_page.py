
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class HomePage:

    URL = "https://sauce-demo.myshopify.com/"

    # Locators
    PRODUCT_NAMES = (By.CSS_SELECTOR, "section.product-grid h3")
    PRODUCT_PRICES = (By.CSS_SELECTOR, "section.product-grid h4")
    LOGO = (By.ID, "logo")
    MENU = (By.ID, "main-menu")
    HOME_LINK = (By.CSS_SELECTOR, "#main-menu a[href='/']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        self.driver.get(self.URL)

    def get_product_names(self):
        products = self.wait.until(
            EC.visibility_of_all_elements_located(self.PRODUCT_NAMES)
        )
        return [product.text.strip() for product in products]

    def get_product_prices(self):
        prices = self.driver.find_elements(*self.PRODUCT_PRICES)
        return [price.text.strip() for price in prices]

    def is_logo_visible(self):
        return self.driver.find_element(*self.LOGO).is_displayed()

    def is_menu_visible(self):
        return self.driver.find_element(*self.MENU).is_displayed()

    def is_home_link_visible(self):
        return self.driver.find_element(*self.HOME_LINK).is_displayed()
