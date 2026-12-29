BACKPACK = "sauce-labs-backpack"
BIKE_LIGHT = "sauce-labs-bike-light"


def test_sort_by_price_low_to_high(shop):
    shop.sort_by("Price (low to high)")
    prices = shop.prices()
    assert len(prices) == 6
    assert prices == sorted(prices)


def test_cart_count_goes_up_and_down(shop):
    shop.add_to_cart(BACKPACK)
    shop.add_to_cart(BIKE_LIGHT)
    assert shop.cart_count() == 2
    shop.remove_from_cart(BACKPACK)
    assert shop.cart_count() == 1


def test_cart_shows_the_product_that_was_added(shop):
    shop.add_to_cart(BACKPACK)
    shop.open_cart()
    assert shop.cart_items() == ["Sauce Labs Backpack"]


def test_full_checkout(shop):
    shop.add_to_cart(BACKPACK)
    shop.open_cart()
    shop.start_checkout()
    shop.fill_details("Test", "User", "12345")
    shop.finish()
    assert shop.confirmation() == "Thank you for your order!"


def test_checkout_needs_a_postcode(shop):
    shop.add_to_cart(BACKPACK)
    shop.open_cart()
    shop.start_checkout()
    shop.fill_details("Test", "User", "")
    assert "Postal Code is required" in shop.error_message()
