import pytest

from pages.login_page import LoginPage
from pages.shop_page import ShopPage
from tests.conftest import PASSWORD, USER


def test_correct_login_opens_the_shop(driver):
    LoginPage(driver).open().login(USER, PASSWORD)
    assert ShopPage(driver).wait_until_open().is_open()


@pytest.mark.parametrize(
    "username, password, expected",
    [
        (USER, "wrong_password", "do not match"),
        ("", "", "Username is required"),
        (USER, "", "Password is required"),
        ("locked_out_user", PASSWORD, "locked out"),
    ],
    ids=["wrong_password", "both_empty", "no_password", "locked_user"],
)
def test_bad_login_shows_an_error(driver, username, password, expected):
    page = LoginPage(driver).open()
    page.login(username, password)
    assert expected in page.error_message()
    assert not ShopPage(driver).is_open()
