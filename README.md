# Demo shop tests

Automated browser tests for [saucedemo.com](https://www.saucedemo.com), a public practice shop, written in Python with Selenium and pytest.

## What is tested

- **Login:** correct login, wrong password, empty fields and a locked account
- **Products:** sorting by price
- **Cart:** adding and removing products
- **Checkout:** a full order, and an order with no postcode

If a test fails, a screenshot is saved in `screenshots/`. Every run also writes `report.html`.

## How to run it

You need Python and Google Chrome.

    python -m venv .venv
    .venv\Scripts\python -m pip install -r requirements.txt
    .venv\Scripts\python -m pytest

Add `--show` to watch the browser while it works.

## How it is organised

- `pages/` knows how to use each page, such as which button to click.
- `tests/` says what should happen.
- `tests/conftest.py` opens Chrome and resets the site before each test.
