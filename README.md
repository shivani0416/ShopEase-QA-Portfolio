# ShopEase QA Portfolio

## Project Overview

ShopEase QA Portfolio is a software testing project demonstrating manual testing and automation testing using a Shopify demo storefront.

Application Under Test: https://sauce-demo.myshopify.com/

## Tools and Technologies

- Python 3.12
- Selenium WebDriver
- Pytest
- Visual Studio Code
- Git and GitHub
- Chrome Browser
- Microsoft Excel

## Project Structure

- 02_Manual_Testing/ - Manual test cases and execution documentation.
- 06_Automation/ - Selenium automation framework and test scripts.
- 07_Test_Reports/ - Test execution reports.
- requirements.txt - Python dependencies.
- .gitignore - Files excluded from Git.

## Manual Testing

- Prepared and executed 170 manual test cases.
- Covered different application modules and functional scenarios.
- Documented test execution results.

## Automation Testing

Automation is implemented using Python, Selenium WebDriver and Pytest.

Framework features:
- Page Object Model (POM)
- Reusable Pytest fixtures
- Explicit waits
- Assertions for result validation

### Automated Modules

- Homepage smoke testing
- Product page image verification
- Search functionality
- Shopping cart functionality

### Cart Test Scenarios

- Add a single product.
- Add the same product multiple times.
- Update product quantity.
- Remove a product.
- Verify the empty cart message.

## How to Run the Automation Tests

### 1. Clone the repository

    git clone https://github.com/shivani0416/ShopEase-QA-Portfolio.git

### 2. Navigate to the automation folder

    cd ShopEase-QA-Portfolio/06_Automation

### 3. Create a virtual environment

    python -m venv .venv

### 4. Activate the virtual environment (Windows PowerShell)

    .venv\Scripts\Activate.ps1

### 5. Install dependencies

    pip install -r ../requirements.txt

### 6. Run the tests

    python -m pytest -v -s

## Project Status

The homepage, product page, search and cart automation modules have been developed and tested.

Additional scenarios, including cart persistence, are planned for further development.

## Author

Shivani

QA Testing | Manual Testing | Selenium Automation
