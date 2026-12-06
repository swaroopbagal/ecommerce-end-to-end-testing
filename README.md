# E-Commerce End-to-End UI Testing

A browser automation project for validating a typical online shopping journey on the public [SauceDemo](https://www.saucedemo.com/) training application. The project uses **Python, Selenium WebDriver, PyTest and Page Object Model**.

<p>
<img src="https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white" alt="Python"/>
<img src="https://img.shields.io/badge/Selenium-43B02A?logo=selenium&logoColor=white" alt="Selenium"/>
<img src="https://img.shields.io/badge/PyTest-0A9EDC" alt="PyTest"/>
<img src="https://img.shields.io/badge/UI%20Testing-E--Commerce-6C5CE7" alt="UI testing"/>
</p>

## Business flow covered

1. Authenticate with valid credentials.
2. Validate rejection of invalid credentials.
3. Verify the products page is displayed.
4. Add a product to the shopping cart.
5. Confirm the selected product in the cart.
6. Complete the demo checkout flow and verify the confirmation screen.

## Application and test data

- Application: https://www.saucedemo.com/
- Demo username: `standard_user`
- Demo password: `secret_sauce`

Use only the public demo credentials and synthetic data. Do not enter real personal or payment information.

## Technology stack

- Python 3.10+
- Selenium WebDriver 4
- PyTest
- Page Object Model (POM)
- pytest-html (where configured)
- GitHub Actions workflow

## Setup

```bash
git clone https://github.com/swaroopbagal/ecommerce-end-to-end-testing.git
cd ecommerce-end-to-end-testing
python -m venv venv
```

Activate the environment:

```bash
# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Execute tests

```bash
pytest -v
```

For an HTML report (create the `reports` directory first if it does not exist):

```bash
pytest --html=reports/report.html --self-contained-html
```

## Project organisation

- `pages/` – page-level objects and reusable browser actions
- `tests/` – UI test cases
- `conftest.py` – shared browser fixtures
- `.github/workflows/` – CI workflow configuration

## QA practices demonstrated

- User-journey-based test design
- Positive and negative login validation
- Shopping cart and checkout verification
- Reusable browser actions and explicit waits
- Assertions against visible application behavior
- Repeatable local and CI execution

## Execution integrity

This is a portfolio practice project using a third-party demo application. Run the test suite locally or inspect the Actions tab to confirm current execution results. The README does not claim a pass rate without a verified run.

## Author

**Swaroop Bagal** · MCA Graduate · C-DAC Certified  
[GitHub](https://github.com/swaroopbagal) · [LinkedIn](https://www.linkedin.com/in/swaroop-bagal/) · [Email](mailto:swaroopbagal06@gmail.com)
