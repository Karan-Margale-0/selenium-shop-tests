from selenium.webdriver.common.by import By

URL = "https://www.saucedemo.com/"


class LoginPage:
    """Everything the tests can do on the login page."""

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get(URL)
        return self

    def login(self, username, password):
        self.driver.find_element(By.ID, "user-name").send_keys(username)
        self.driver.find_element(By.ID, "password").send_keys(password)
        self.driver.find_element(By.ID, "login-button").click()

    def error_message(self):
        return self.driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text
