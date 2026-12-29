from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

URL = "https://www.saucedemo.com/"


class LoginPage:
    """Everything the tests can do on the login page."""

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get(URL)
        return self

    def login(self, username, password):
        self._find(By.ID, "user-name").send_keys(username)
        self._find(By.ID, "password").send_keys(password)
        self._find(By.ID, "login-button").click()

    def error_message(self):
        return self._find(By.CSS_SELECTOR, "[data-test='error']").text

    def _find(self, by, value):
        """Wait for the page to show something before using it."""
        return WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((by, value)))
