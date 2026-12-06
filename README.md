# E-Commerce End-to-End Testing | Selenium + Python + Pytest

A UI automation portfolio project for the public demo store [SauceDemo](https://www.saucedemo.com/).

## Tech stack
- Python 3.10+
- Selenium WebDriver 4
- Pytest
- Page Object Model (POM)
- pytest-html
- GitHub Actions

## Scenarios covered
1. Login with valid credentials
2. Login with invalid password
3. Verify the products page
4. Add a product to the cart
5. Verify cart contents
6. Complete checkout and verify order confirmation

**Demo credentials:** `standard_user` / `secret_sauce`. Use only this public training site and its demo data. Do not enter real personal or payment information.

## Setup
```bash
git clone https://github.com/swaroopbagal/ecommerce-end-to-end-testing.git
cd ecommerce-end-to-end-testing
python -m venv venv
# Windows: venv\\Scripts\\activate
# macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
```

Install Chrome. Recent Selenium versions use Selenium Manager to manage the browser driver.

## Run
```bash
pytest
```

Generate an HTML report:
```bash
pytest --html=reports/report.html --self-contained-html
```

## Structure
- `pages/` – Page Object classes
- `tests/` – Automated test cases
- `conftest.py` – Browser fixture
- `.github/workflows/` – CI workflow

Tests use explicit waits. Execution depends on the demo website being available. The test suite has been added to the repository; run it locally or through GitHub Actions to verify the current result.

## Author
Swaroop Bagal | [GitHub](https://github.com/swaroopbagal)
