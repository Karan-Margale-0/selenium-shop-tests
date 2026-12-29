"""Shared setup: opens Chrome, resets the site for each test, and takes a screenshot if one fails."""
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.common.exceptions import WebDriverException

from pages.login_page import URL, LoginPage
from pages.shop_page import ShopPage

# Public practice accounts, shown on the login page of the demo site.
USER = "standard_user"
PASSWORD = "secret_sauce"


def pytest_addoption(parser):
    parser.addoption("--show", action="store_true", help="show the browser while testing")


@pytest.fixture(scope="session")
def browser(request):
    """One Chrome window shared by all tests, which is much faster than one each."""
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1280,900")
    # A clean guest window, so Chrome's password pop-up doesn't cover the page.
    options.add_argument("--guest")
    if not request.config.getoption("--show"):
        options.add_argument("--headless=new")
    chrome = webdriver.Chrome(options=options)
    yield chrome
    chrome.quit()


@pytest.fixture
def driver(browser):
    """Clear the login and cart first, so tests can't affect each other."""
    browser.get(URL)
    browser.delete_all_cookies()
    browser.execute_script("window.localStorage.clear(); window.sessionStorage.clear();")
    return browser


@pytest.fixture
def shop(driver):
    """Start a test already logged in."""
    LoginPage(driver).open().login(USER, PASSWORD)
    return ShopPage(driver).wait_until_open()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed and "driver" in item.funcargs:
        folder = Path("screenshots")
        folder.mkdir(exist_ok=True)
        try:
            item.funcargs["driver"].save_screenshot(str(folder / f"{item.name}.png"))
        except WebDriverException:
            print("Chrome stopped working, so there is no screenshot.")
