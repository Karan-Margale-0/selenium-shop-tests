from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait


class ShopPage:
    """The product list, cart and checkout pages."""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # Product list
    def is_open(self):
        return "inventory" in self.driver.current_url

    def wait_until_open(self):
        self._find(By.CLASS_NAME, "inventory_list")
        return self

    def sort_by(self, visible_text):
        box = self._find(By.CLASS_NAME, "product_sort_container")
        Select(box).select_by_visible_text(visible_text)

    def prices(self):
        items = self.driver.find_elements(By.CLASS_NAME, "inventory_item_price")
        return [float(item.text.replace("$", "")) for item in items]

    def add_to_cart(self, product_id):
        self._click(By.ID, f"add-to-cart-{product_id}")

    def remove_from_cart(self, product_id):
        self._click(By.ID, f"remove-{product_id}")

    def cart_count(self):
        badge = self.driver.find_elements(By.CLASS_NAME, "shopping_cart_badge")
        return int(badge[0].text) if badge else 0

    # Cart and checkout
    def open_cart(self):
        self._click(By.CLASS_NAME, "shopping_cart_link")
        self._find(By.ID, "checkout")

    def cart_items(self):
        return [i.text for i in self.driver.find_elements(By.CLASS_NAME, "inventory_item_name")]

    def start_checkout(self):
        self._click(By.ID, "checkout")
        self.wait.until(EC.url_contains("checkout-step-one"))

    def fill_details(self, first, last, postcode):
        for field, value in (("first-name", first), ("last-name", last), ("postal-code", postcode)):
            self._find(By.ID, field).send_keys(value)
        self._click(By.ID, "continue")

    def error_message(self):
        return self._find(By.CSS_SELECTOR, "[data-test='error']").text

    def finish(self):
        self._click(By.ID, "finish")

    def confirmation(self):
        return self._find(By.CLASS_NAME, "complete-header").text

    def _find(self, by, value):
        """Wait for the page to show something before using it."""
        return self.wait.until(EC.visibility_of_element_located((by, value)))

    def _click(self, by, value):
        self.wait.until(EC.element_to_be_clickable((by, value))).click()
