# ShopEase QA Portfolio

## Project Overview

ShopEase QA Portfolio is an end-to-end software testing project demonstrating manual testing and automation testing using a Shopify demo storefront.

**Application Under Test:** https://sauce-demo.myshopify.com/

The project covers functional testing of key e-commerce workflows, including homepage navigation, product details, search, shopping cart operations, cart persistence, and checkout order-summary validation.

## Tools and Technologies

- Python 3.12
- Selenium WebDriver 4.55
- Pytest 9.2
- Page Object Model (POM)
- Visual Studio Code
- Git and GitHub
- Chrome Browser
- Microsoft Excel
- JUnit XML Test Reports

## Project Structure

```text
ShopEase_QA_Portfolio/
│
├── 02_Manual_Testing/
│   └── Sauce_Demo_Test_Cases.xlsx
│
├── 06_Automation/
│   ├── pages/
│   │   ├── home_page.py
│   │   ├── search_page.py
│   │   ├── cart_page.py
│   │   └── checkout_page.py
│   │
│   ├── tests/
│   │   ├── test_home_page.py
│   │   ├── test_homepage_smoke.py
│   │   ├── test_product_page.py
│   │   ├── test_search.py
│   │   ├── test_cart.py
│   │   └── test_checkout.py
│   │
│   ├── conftest.py
│   └── Sauce_Demo_Test_Cases_with_Automation_Mapping.xlsx
│
├── 07_Test_Reports/
│   └── automation-results.xml
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Manual Testing

- Prepared and executed 170 manual test cases.
- Covered multiple application modules and functional scenarios.
- Documented test cases, expected results, actual results, and execution status.
- Maintained an automation mapping workbook to track automation coverage and execution status.

## Automation Testing

Automation is implemented using Python, Selenium WebDriver, and Pytest.

### Framework Features

- Page Object Model (POM) for maintainable and reusable page interactions.
- Reusable Pytest fixtures for browser setup and teardown.
- Explicit waits for reliable synchronization with web elements.
- Assertions for validating actual application behaviour against expected results.
- JUnit XML reporting for test execution results.

### Automated Modules and Coverage

**1. Homepage**
- Page title verification.
- Homepage smoke testing.
- Product names and prices verification.
- Logo and navigation menu visibility.

**2. Product Page**
- Product image visibility verification.

**3. Search Functionality**
- Valid full product-name search.
- Keyword-based search.
- Partial product-name search.
- Case-insensitive search.
- Non-existent product search.
- Blank and whitespace-only searches.
- Leading and trailing spaces.
- Special-character search.
- Very long search input.
- Numeric search input.

**4. Shopping Cart**
- Add a single product.
- Add the same product multiple times.
- Update product quantity.
- Remove a product.
- Verify empty cart message.
- Verify cart persistence after page refresh.
- Verify cart persistence while navigating between pages.
- Verify cart persistence after browser restart.
- Verify cart persistence across two browser tabs.
- Verify Continue Shopping navigation.

**5. Checkout**
- Verify checkout page navigation.
- Verify product name in the order summary.
- Verify product quantity.
- Verify grand total.

The checkout test validates the order summary without entering customer or payment details or submitting an order.

## Test Execution Results

**Latest full automation execution:**

- Total test cases: 25
- Passed: 25
- Failed: 0
- Execution time: 268.20 seconds (4 minutes 28 seconds)

**Result: 100% tests passed in the latest recorded execution.**

JUnit XML report generated at:

`07_Test_Reports/automation-results.xml`

## How to Run the Automation Tests

### 1. Clone the repository

```bash
git clone https://github.com/shivani0416/ShopEase-QA-Portfolio.git
```

### 2. Navigate to the automation folder

```bash
cd ShopEase-QA-Portfolio/06_Automation
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment (Windows PowerShell)

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r ../requirements.txt
```

### 6. Run all automation tests

```bash
python -m pytest -v -s
```

### 7. Generate a JUnit XML report

```powershell
python -m pytest -v -s --junitxml=..\07_Test_Reports\automation-results.xml
```

## Project Status

The homepage, product page, search, shopping cart, and checkout automation modules have been implemented.

The latest full automation execution completed successfully with **25 passed and 0 failed**.

The project demonstrates practical experience in manual testing, Selenium automation, Pytest, Page Object Model implementation, test documentation, and test reporting.

## Author

**Shivani**

QA Testing | Manual Testing | Selenium Automation