
from pages.home_page import HomePage


def test_homepage_smoke(driver):

    # Create homepage object
    home = HomePage(driver)

    # Open website
    home.open()

    # Verify page title
    assert driver.title.strip() == "Sauce Demo"

    # Verify product names
    expected_names = ["Grey jacket", "Noir jacket", "Striped top"]
    actual_names = home.get_product_names()
    assert actual_names == expected_names

    # Verify product prices
    expected_prices = ["£55.00", "£60.00", "£50.00"]
    actual_prices = home.get_product_prices()
    assert actual_prices == expected_prices

    # Verify logo
    assert home.is_logo_visible()

    # Verify navigation menu
    assert home.is_menu_visible()

    # Verify Home link
    assert home.is_home_link_visible()

    print("Homepage smoke test completed successfully!")
    print("POM and Pytest fixture implementation verified.")
