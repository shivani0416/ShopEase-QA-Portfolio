
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_product_image_is_displayed(driver):

    driver.get(
        "https://sauce-demo.myshopify.com/collections/frontpage/products/grey-jacket"
    )

    wait = WebDriverWait(driver, 10)

    product_image = wait.until(
        EC.visibility_of_element_located((By.ID, "feature-image"))
    )

    assert product_image.is_displayed()

    print("Product image is displayed successfully!")