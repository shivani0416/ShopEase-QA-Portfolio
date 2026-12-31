import time

from pages.search_page import SearchPage


def test_search_with_valid_full_product_name(driver):
    search_page = SearchPage(driver)
    search_page.search_product("Grey jacket")

    actual_results = search_page.get_result_product_names()
    expected_results = ["Grey jacket", "Noir jacket"]

    print("TC_021 Search Results:", actual_results)

    assert actual_results == expected_results


def test_search_keyword_matching_multiple_products(driver):
    search_page = SearchPage(driver)
    search_page.search_product("jacket")

    actual_results = search_page.get_result_product_names()
    expected_results = ["Grey jacket", "Noir jacket"]

    print("TC_022 Search Results:", actual_results)

    assert actual_results == expected_results


def test_search_with_partial_product_name(driver):
    search_page = SearchPage(driver)
    search_page.search_product("Grey")

    actual_results = search_page.get_result_product_names()
    expected_results = ["Grey jacket", "Brown Shades"]

    print("TC_023 Search Results:", actual_results)

    assert actual_results == expected_results


def test_search_is_case_insensitive(driver):
    search_page = SearchPage(driver)
    search_page.search_product("GREY JACKET")

    actual_results = search_page.get_result_product_names()
    expected_results = ["Grey jacket", "Noir jacket"]

    print("TC_024 Search Results:", actual_results)

    assert actual_results == expected_results


def test_search_with_nonexistent_product(driver):
    search_page = SearchPage(driver)
    search_page.search_product("XYZ123NonExistent")

    actual_message = search_page.get_no_results_message()

    print("TC_025 Search Message:", actual_message)

    assert "No results found" in actual_message


def test_search_with_blank_input(driver):
    search_page = SearchPage(driver)
    search_page.search_product("")

    actual_message = search_page.get_empty_search_message()

    print("TC_026 Search Message:", actual_message)

    assert "No search performed" in actual_message


def test_search_with_whitespace_only_input(driver):
    search_page = SearchPage(driver)
    search_page.search_product("   ")

    actual_message = search_page.get_empty_search_message()

    print("TC_027 Search Message:", actual_message)

    assert "No search performed" in actual_message


def test_search_with_leading_and_trailing_spaces(driver):
    search_page = SearchPage(driver)
    search_page.search_product("  jacket  ")

    actual_results = search_page.get_result_product_names()
    expected_results = ["Grey jacket", "Noir jacket"]

    print("TC_028 Search Results:", actual_results)

    assert actual_results == expected_results



def test_search_with_special_characters(driver):
    search_page = SearchPage(driver)
    search_page.search_product("@#$%^&*")

    actual_results = search_page.get_result_product_names(
        expected_count=7
    )

    print("TC_029 Search Results:", actual_results)
    print("TC_029 Total Results:", len(actual_results))

    assert len(actual_results) == 7



def test_search_with_very_long_text(driver):
    search_page = SearchPage(driver)

    long_text = "a" * 300

    search_page.search_product(long_text)

    actual_message = search_page.get_no_results_message()

    print("TC_030 Search Message:", actual_message)

    assert "No results found" in actual_message


def test_search_with_numbers(driver):
    search_page = SearchPage(driver)
    search_page.search_product("55")

    actual_results = search_page.get_result_product_names()

    print("TC_031 Search Results:", actual_results)

    assert actual_results == []

    actual_message = search_page.get_no_results_message()

    print("TC_031 Search Message:", actual_message)

    assert "No results found" in actual_message