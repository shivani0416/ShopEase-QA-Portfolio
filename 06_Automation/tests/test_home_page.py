
def test_home_page(driver):
    driver.get("https://sauce-demo.myshopify.com")

    print("Page Title:", driver.title)

    assert driver.title.strip() != ""
